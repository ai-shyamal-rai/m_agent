export default function ErrorState({
  message = "Something went wrong. Try again.",
  onRetry,
  retryLabel = "Retry",
}) {
  const handleRetry = () => {
    if (typeof onRetry === "function") onRetry();
  };

  return (
    <div className="ds-alert tone-danger" role="alert" data-testid="error-state">
      <i aria-hidden="true">
        <svg
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="1.8"
          strokeLinecap="round"
          strokeLinejoin="round"
        >
          <path d="M12 3 22 20H2L12 3Z" />
          <path d="M12 9v5m0 3h.01" />
        </svg>
      </i>
      <div>
        <strong>{message}</strong>
        {typeof onRetry === "function" ? (
          <button
            type="button"
            className="ds-btn secondary"
            data-testid="error-state-retry"
            onClick={handleRetry}
          >
            {retryLabel}
          </button>
        ) : null}
      </div>
    </div>
  );
}
