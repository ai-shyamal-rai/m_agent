export default function EmptyState({
  message = "No items yet.",
  actionLabel,
  onAction,
}) {
  const handleAction = () => {
    if (typeof onAction === "function") onAction();
  };

  return (
    <div className="ds-empty" role="status" data-testid="empty-state">
      <p>{message}</p>
      {actionLabel && typeof onAction === "function" ? (
        <button
          type="button"
          className="ds-btn primary"
          data-testid="empty-state-action"
          onClick={handleAction}
        >
          {actionLabel}
        </button>
      ) : null}
    </div>
  );
}
