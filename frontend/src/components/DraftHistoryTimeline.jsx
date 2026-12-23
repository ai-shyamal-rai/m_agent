import { useCallback, useEffect, useState } from "react";
import { api } from "../services/api.js";

function formatDate(value) {
  if (!value) return "—";
  const date = new Date(value);
  return Number.isNaN(date.getTime())
    ? "—"
    : new Intl.DateTimeFormat(undefined, {
        dateStyle: "medium",
        timeStyle: "short",
      }).format(date);
}

export default function DraftHistoryTimeline({ draftId }) {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [attempt, setAttempt] = useState(0);

  const loadEvents = useCallback(async (signal) => {
    setLoading(true);
    setError("");
    try {
      const result = await api.getDraftActivity(draftId);
      if (!signal.aborted) {
        setEvents(Array.isArray(result) ? result : []);
      }
    } catch (requestError) {
      if (!signal.aborted) {
        setError(requestError?.message || "Could not load draft history. Try again.");
      }
    } finally {
      if (!signal.aborted) setLoading(false);
    }
  }, [draftId]);

  useEffect(() => {
    const controller = new AbortController();
    loadEvents(controller.signal);
    return () => controller.abort();
  }, [loadEvents, attempt]);

  const handleRetry = () => setAttempt((current) => current + 1);

  return (
    <section className="ds-card" aria-labelledby="draft-history-title" data-testid="draft-history">
      <div className="ds-card-head">
        <div className="ds-card-title">
          <div>
            <h2 className="ds-h3" id="draft-history-title">Draft history</h2>
          </div>
        </div>
      </div>
      <div className="ds-card-body">
        {loading ? (
          <p className="ds-muted" role="status" data-testid="draft-history-loading">Loading draft history…</p>
        ) : error ? (
          <div className="ds-alert tone-danger" role="alert" data-testid="draft-history-error">
            <i aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                <path d="M12 3 22 20H2L12 3Z" />
                <path d="M12 9v5m0 3h.01" />
              </svg>
            </i>
            <div>
              <strong>{error}</strong>
              <button type="button" className="ds-btn secondary" data-testid="draft-history-retry" onClick={handleRetry}>
                Retry
              </button>
            </div>
          </div>
        ) : events.length === 0 ? (
          <div className="ds-empty" data-testid="draft-history-empty">No activity has been recorded for this draft yet.</div>
        ) : (
          <ol className="ds-timeline" data-testid="draft-history-events">
            {events.map((event, index) => (
              <li className="ds-timeline-item" key={event?.id ?? `event-${index}`} data-testid="draft-history-event">
                <div className="ds-timeline-content">
                  <strong>{event?.title ?? "Draft activity"}</strong>
                  {event?.text ? <p className="ds-text">{event.text}</p> : null}
                  <time className="ds-muted" dateTime={event?.created_at ?? undefined}>
                    {formatDate(event?.created_at)}
                  </time>
                </div>
              </li>
            ))}
          </ol>
        )}
      </div>
    </section>
  );
}
