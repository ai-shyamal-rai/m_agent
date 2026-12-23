export default function LoadingSpinner({ label = "Loading…" }) {
  return (
    <div className="ds-loading" role="status" aria-live="polite" data-testid="loading-spinner">
      <span className="ds-spinner" aria-hidden="true" />
      <span>{label}</span>
    </div>
  );
}
