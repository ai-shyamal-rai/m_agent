"""Time-series forecasting for generated analytics projects.

Emitted by the Agentic SDLC pipeline so that a project whose BRD asks for
forecasting gets a real, working implementation instead of a placeholder that
returns an empty list.

Design notes:
- `statsmodels`, `numpy` and `pandas` are optional at runtime. When they are
  absent, or when the series is too short for an econometric model, this module
  degrades to a deterministic drift/naive forecast and says so in `warnings`
  rather than raising. A forecast endpoint must not 500 because a model could
  not converge.
- Every model returns the same envelope, so the API layer never branches on
  which model ran.
"""

from __future__ import annotations

import math
import statistics
from typing import Any, Iterable, Sequence

# Two-sided normal critical values for the supported confidence levels.
_Z_SCORES = {0.80: 1.281552, 0.90: 1.644854, 0.95: 1.959964, 0.99: 2.575829}

SUPPORTED_MODELS = ("auto", "naive", "drift", "ets", "arima")

# Minimum observations before a model is worth fitting at all.
_MIN_OBSERVATIONS = {"naive": 1, "drift": 2, "ets": 6, "arima": 12}


class ForecastError(ValueError):
    """Raised only for input the caller can fix (empty series, bad horizon)."""


def _clean_series(values: Iterable[Any]) -> list[float]:
    """Drop nulls and non-numerics, preserving order."""

    cleaned: list[float] = []
    for value in values or []:
        if value is None or isinstance(value, bool):
            continue
        try:
            number = float(value)
        except (TypeError, ValueError):
            continue
        if math.isnan(number) or math.isinf(number):
            continue
        cleaned.append(number)
    return cleaned


def _z_score(confidence: float) -> float:
    if confidence in _Z_SCORES:
        return _Z_SCORES[confidence]
    # Nearest supported level beats rejecting the request.
    return _Z_SCORES[min(_Z_SCORES, key=lambda level: abs(level - confidence))]


def _select_model(count: int) -> str:
    for name in ("arima", "ets", "drift"):
        if count >= _MIN_OBSERVATIONS[name]:
            return name
    return "naive"


def _naive(series: Sequence[float], horizon: int) -> list[float]:
    return [series[-1]] * horizon


def _drift(series: Sequence[float], horizon: int) -> list[float]:
    """Straight-line continuation of the average period-over-period change."""

    slope = (series[-1] - series[0]) / (len(series) - 1)
    return [series[-1] + slope * (step + 1) for step in range(horizon)]


def _residual_sigma(series: Sequence[float]) -> float:
    """Std-dev of first differences — the spread a naive forecast has to admit."""

    if len(series) < 3:
        return abs(series[-1]) * 0.1 if series else 0.0
    diffs = [series[i] - series[i - 1] for i in range(1, len(series))]
    try:
        return float(statistics.stdev(diffs))
    except statistics.StatisticsError:
        return 0.0


def _widening_bounds(
    points: Sequence[float], sigma: float, z: float
) -> list[tuple[float, float]]:
    """Intervals grow with the square root of the horizon, as a random walk does."""

    return [
        (value - z * sigma * math.sqrt(step + 1), value + z * sigma * math.sqrt(step + 1))
        for step, value in enumerate(points)
    ]


def _fit_arima(series: Sequence[float], horizon: int, confidence: float):
    from statsmodels.tsa.arima.model import ARIMA

    fitted = ARIMA(list(series), order=(1, 1, 1)).fit()
    result = fitted.get_forecast(steps=horizon)
    mean = [float(value) for value in result.predicted_mean]
    interval = result.conf_int(alpha=round(1.0 - confidence, 10))
    bounds = []
    for row in range(horizon):
        try:  # numpy ndarray
            lower, upper = float(interval[row][0]), float(interval[row][1])
        except (TypeError, IndexError, KeyError):  # pandas DataFrame
            lower, upper = float(interval.iloc[row, 0]), float(interval.iloc[row, 1])
        bounds.append((lower, upper))
    return mean, bounds


def _fit_ets(series: Sequence[float], horizon: int, confidence: float):
    from statsmodels.tsa.holtwinters import ExponentialSmoothing

    fitted = ExponentialSmoothing(list(series), trend="add", seasonal=None).fit()
    mean = [float(value) for value in fitted.forecast(horizon)]
    residuals = [
        float(actual) - float(predicted)
        for actual, predicted in zip(series, fitted.fittedvalues)
    ]
    try:
        sigma = float(statistics.stdev(residuals))
    except statistics.StatisticsError:
        sigma = 0.0
    return mean, _widening_bounds(mean, sigma, _z_score(confidence))


def forecast_series(
    values: Iterable[Any],
    horizon: int,
    model: str = "auto",
    confidence: float = 0.95,
    periods: Sequence[Any] | None = None,
) -> dict[str, Any]:
    """Forecast `horizon` steps ahead from a historical series.

    Returns {"model_used", "requested_model", "horizon", "confidence",
             "observations", "points": [{"period", "value", "lower", "upper"}],
             "warnings": [...]}.

    Never raises for a model that will not fit — it falls back and records why.
    """

    if not isinstance(horizon, int) or horizon < 1:
        raise ForecastError("horizon must be a positive integer")
    requested = (model or "auto").lower()
    if requested not in SUPPORTED_MODELS:
        raise ForecastError(
            f"unsupported model {model!r}; choose one of {', '.join(SUPPORTED_MODELS)}"
        )

    series = _clean_series(values)
    if not series:
        raise ForecastError("no numeric observations to forecast from")

    warnings: list[str] = []
    chosen = _select_model(len(series)) if requested == "auto" else requested
    if len(series) < _MIN_OBSERVATIONS[chosen]:
        downgraded = _select_model(len(series))
        warnings.append(
            f"{chosen} needs at least {_MIN_OBSERVATIONS[chosen]} observations but "
            f"got {len(series)}; used {downgraded} instead"
        )
        chosen = downgraded

    mean: list[float]
    bounds: list[tuple[float, float]]
    z = _z_score(confidence)
    if chosen in ("arima", "ets"):
        try:
            mean, bounds = (
                _fit_arima(series, horizon, confidence)
                if chosen == "arima"
                else _fit_ets(series, horizon, confidence)
            )
        except ImportError:
            warnings.append(f"statsmodels is not installed; fell back from {chosen} to drift")
            chosen = "drift" if len(series) >= 2 else "naive"
            mean = _drift(series, horizon) if chosen == "drift" else _naive(series, horizon)
            bounds = _widening_bounds(mean, _residual_sigma(series), z)
        except Exception as exc:  # a non-converging fit must not 500 the endpoint
            warnings.append(f"{chosen} failed to fit ({exc}); fell back to drift")
            chosen = "drift" if len(series) >= 2 else "naive"
            mean = _drift(series, horizon) if chosen == "drift" else _naive(series, horizon)
            bounds = _widening_bounds(mean, _residual_sigma(series), z)
    else:
        mean = _drift(series, horizon) if chosen == "drift" else _naive(series, horizon)
        bounds = _widening_bounds(mean, _residual_sigma(series), z)

    labels = list(periods)[:horizon] if periods else list(range(1, horizon + 1))
    while len(labels) < horizon:
        labels.append(len(labels) + 1)

    return {
        "model_used": chosen,
        "requested_model": requested,
        "horizon": horizon,
        "confidence": confidence,
        "observations": len(series),
        "points": [
            {
                "period": labels[step],
                "value": round(mean[step], 6),
                "lower": round(bounds[step][0], 6),
                "upper": round(bounds[step][1], 6),
            }
            for step in range(horizon)
        ],
        "warnings": warnings,
    }


def detect_anomalies(
    values: Iterable[Any],
    sensitivity: float = 3.0,
    periods: Sequence[Any] | None = None,
) -> list[dict[str, Any]]:
    """Flag observations whose period-over-period change is an outlier.

    Scores first differences against a median-absolute-deviation scale, which
    needs no training and stays stable on the short annual series these projects
    work with.

    MAD is zero whenever more than half the changes are identical -- common in
    clean or synthetic series. Falling back to a standard deviation there is
    wrong: the outlier inflates the scale it is measured against and masks
    itself. When the baseline is that regular, any departure from it is the
    anomaly, subject to a floor of 1% of the series level so floating-point
    noise is not reported.
    """

    series = _clean_series(values)
    if len(series) < 4:
        return []
    diffs = [series[i] - series[i - 1] for i in range(1, len(series))]
    median = statistics.median(diffs)
    deviations = [abs(diff - median) for diff in diffs]
    mad = statistics.median(deviations)

    if mad > 0:
        scale = mad * 1.4826
        threshold = sensitivity * scale
    else:
        if not any(deviation > 0 for deviation in deviations):
            return []  # a perfectly constant series has no anomalies
        level = max(abs(value) for value in series) or 1.0
        threshold = level * 0.01
        scale = threshold / sensitivity

    labels = list(periods) if periods else list(range(len(series)))
    anomalies = []
    for index, diff in enumerate(diffs, start=1):
        deviation = abs(diff - median)
        if deviation < threshold:
            continue
        score = deviation / scale if scale > 0 else float(sensitivity)
        anomalies.append(
            {
                "period": labels[index] if index < len(labels) else index,
                "value": series[index],
                "previous_value": series[index - 1],
                "change": round(diff, 6),
                "deviation_score": round(score, 4),
                "severity": "high" if score >= sensitivity * 1.5 else "medium",
            }
        )
    return anomalies


# Compatibility aliases. Generated callers are written in parallel batches and
# name this API inconsistently (`run_forecast`, `generate_forecast`, `predict`).
# The pipeline OVERWRITES this file after generation, so a name mismatch here is
# a guaranteed ImportError at container start rather than a model mistake worth
# spending a repair round on. Every alias IS the same function object — no
# caller can get different behaviour by picking a different name.
run_forecast = forecast_series
generate_forecast = forecast_series
forecast = forecast_series
predict_series = forecast_series
project_series = forecast_series
run_simulation = forecast_series
simulate_forecast = forecast_series
run_anomaly_detection = detect_anomalies
find_anomalies = detect_anomalies
detect_series_anomalies = detect_anomalies


def forecast_accuracy_metrics(actual: Sequence[Any], predicted: Sequence[Any]) -> dict[str, float | int | None]:
    """MAE, RMSE, MAPE and sMAPE of ``predicted`` against ``actual``.

    Pairs with a null or non-numeric side are skipped. Percentage metrics are
    None when no pair has a usable denominator.
    """

    pairs: list[tuple[float, float]] = []
    for a, p in zip(actual or [], predicted or []):
        cleaned_a, cleaned_p = _clean_series([a]), _clean_series([p])
        if cleaned_a and cleaned_p:
            pairs.append((cleaned_a[0], cleaned_p[0]))
    if not pairs:
        return {"count": 0, "mae": None, "rmse": None, "mape": None, "smape": None}
    errors = [p - a for a, p in pairs]
    mape_terms = [abs(e / a) for e, (a, _p) in zip(errors, pairs) if a != 0]
    smape_terms = [2 * abs(e) / (abs(a) + abs(p)) for e, (a, p) in zip(errors, pairs) if (abs(a) + abs(p)) != 0]
    return {
        "count": len(pairs),
        "mae": sum(abs(e) for e in errors) / len(errors),
        "rmse": math.sqrt(sum(e * e for e in errors) / len(errors)),
        "mape": 100 * sum(mape_terms) / len(mape_terms) if mape_terms else None,
        "smape": 100 * sum(smape_terms) / len(smape_terms) if smape_terms else None,
    }


calculate_forecast_metrics = forecast_accuracy_metrics
compute_forecast_metrics = forecast_accuracy_metrics
forecast_metrics = forecast_accuracy_metrics
calculate_metrics = forecast_accuracy_metrics
compute_metrics = forecast_accuracy_metrics
calculate_accuracy_metrics = forecast_accuracy_metrics

__all__ = [
    "ForecastError",
    "SUPPORTED_MODELS",
    "forecast_accuracy_metrics",
    "calculate_forecast_metrics",
    "compute_forecast_metrics",
    "forecast_metrics",
    "calculate_metrics",
    "compute_metrics",
    "calculate_accuracy_metrics",
    "forecast_series",
    "detect_anomalies",
    "run_forecast",
    "generate_forecast",
    "forecast",
    "predict_series",
    "project_series",
    "run_simulation",
    "simulate_forecast",
    "run_anomaly_detection",
    "find_anomalies",
    "detect_series_anomalies",
]
