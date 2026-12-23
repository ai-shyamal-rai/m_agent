export default function AlertCard({ title, message, children, tone = "info" }) {
  const content = children ?? message;

  return (
    <div className={`ds-alert tone-${tone}`} role="alert" data-testid="alert-card">
      <i aria-hidden="true">
        <svg
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="1.8"
          strokeLinecap="round"
          strokeLinejoin="round"
        >
          <circle cx="12" cy="12" r="9" />
          <path d="M12 11v5m0-8h.01" />
        </svg>
      </i>
      <div>
        {title ? <strong>{title}</strong> : null}
        {content}
      </div>
    </div>
  );
}
