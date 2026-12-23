import { useEffect } from "react";

export default function AccessLimitDialog({ open, onClose }) {
  useEffect(() => {
    if (!open) return undefined;

    const handleKeyDown = (event) => {
      if (event.key === "Escape" && typeof onClose === "function") {
        onClose();
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [open, onClose]);

  if (!open) return null;

  const handleClose = () => {
    if (typeof onClose === "function") onClose();
  };

  return (
    <div className="ds-modal-backdrop" data-testid="access-limit-backdrop">
      <section
        className="ds-modal"
        role="dialog"
        aria-modal="true"
        aria-labelledby="access-limit-title"
        data-testid="access-limit-dialog"
      >
        <div className="ds-modal-head">
          <div>
            <h2 className="ds-h2" id="access-limit-title">
              Report access limitation
            </h2>
            <p className="ds-muted">This app has no sign-in or permission enforcement.</p>
          </div>
          <button
            type="button"
            className="ds-icon-btn"
            aria-label="Close"
            data-testid="access-limit-close-icon"
            onClick={handleClose}
          >
            <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
              <path d="m6 6 12 12M18 6 6 18" />
            </svg>
          </button>
        </div>
        <div className="ds-modal-body">
          <div className="ds-alert tone-danger" role="alert">
            <i aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                <path d="M12 3 22 20H2L12 3Z" />
                <path d="M12 9v5m0 3h.01" />
              </svg>
            </i>
            <div>
              <strong>Reports are not restricted by this app.</strong>
              Do not store confidential prospect information here unless the surrounding environment already restricts access to authorized users. This prototype cannot grant or revoke report access.
            </div>
          </div>
          <button
            type="button"
            className="ds-btn secondary"
            data-testid="access-limit-close"
            onClick={handleClose}
          >
            Close
          </button>
        </div>
      </section>
    </div>
  );
}
