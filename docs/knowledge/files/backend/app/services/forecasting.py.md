---
type: Source File
title: backend/app/services/forecasting.py
description: Provides time-series forecasting, anomaly detection, and forecast-accuracy calculations for analytics projects.
resource: backend/app/services/forecasting.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 350
symbols: 13
source_sha256: b418d088f2071b626a5be087d73c6a2f67e0e7d800873e9ec2b08e6ea41142c3
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Provides time-series forecasting, anomaly detection, and forecast-accuracy calculations for analytics projects.

# Functions and classes

### `ForecastError` — class · line 32

```
class ForecastError(ValueError)
```

Is a ValueError subclass used to report invalid forecasting input that the caller can correct.

### `_clean_series` — function · line 36

```
def _clean_series(values: Iterable[Any]) -> list[float]
```

Takes an iterable of values and returns finite numeric values in their original order, excluding nulls, booleans, and non-numeric values.

### `_z_score` — function · line 53

```
def _z_score(confidence: float) -> float
```

Takes a confidence level and returns the z-score for that level or its nearest supported confidence level.

### `_select_model` — function · line 60

```
def _select_model(count: int) -> str
```

Takes an observation count and returns arima, ets, drift, or naive according to the configured minimum observation counts.

### `_naive` — function · line 67

```
def _naive(series: Sequence[float], horizon: int) -> list[float]
```

Takes a numeric series and horizon and returns a list repeating the series' last value for the requested number of steps.

### `_drift` — function · line 71

```
def _drift(series: Sequence[float], horizon: int) -> list[float]
```

Takes a numeric series and horizon and returns a forecast extending the average period-over-period change.

### `_residual_sigma` — function · line 78

```
def _residual_sigma(series: Sequence[float]) -> float
```

Takes a numeric series and returns the standard deviation of its first differences, with a fallback for short series.

### `_widening_bounds` — function · line 90

```
def _widening_bounds(points: Sequence[float], sigma: float, z: float) -> list[tuple[float, float]]
```

Takes forecast points, sigma, and a z-score and returns lower and upper bounds for each point, widening with the square root of the forecast step.

### `_fit_arima` — function · line 101

```
def _fit_arima(series: Sequence[float], horizon: int, confidence: float)
```

Takes a numeric series, horizon, and confidence and returns ARIMA forecast means and confidence bounds using statsmodels.

### `_fit_ets` — function · line 118

```
def _fit_ets(series: Sequence[float], horizon: int, confidence: float)
```

Takes a numeric series, horizon, and confidence and returns exponential-smoothing forecast means and bounds based on fitted residuals.

### `forecast_series` — function · line 134

```
def forecast_series(values: Iterable[Any], horizon: int, model: str='auto', confidence: float=0.95, periods: Sequence[Any] | None=None) -> dict[str, Any]
```

Takes values, horizon, optional model and confidence, and optional periods, and returns the selected model, forecast points with bounds, observation count, and warnings; it raises ForecastError for invalid horizon, model, or empty numeric input.

### `detect_anomalies` — function · line 219

```
def detect_anomalies(values: Iterable[Any], sensitivity: float=3.0, periods: Sequence[Any] | None=None) -> list[dict[str, Any]]
```

Takes time-series data and returns the results of anomaly detection for that data.

### `forecast_accuracy_metrics` — function · line 294

```
def forecast_accuracy_metrics(actual: Sequence[Any], predicted: Sequence[Any]) -> dict[str, float | int | None]
```

Takes actual and forecast data and returns forecast accuracy metrics.

# Dependencies

Libraries: `__future__`, `math`, `statistics`, `typing`

# Related

- [Architecture overview](/architecture.md)
