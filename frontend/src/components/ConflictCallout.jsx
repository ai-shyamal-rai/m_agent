export default function ConflictCallout({ conflicts = [], onCorrect }) {
  if (!Array.isArray(conflicts) || conflicts.length === 0) return null;

  const handleCorrect = () => {
    if (typeof onCorrect === "function") onCorrect();
  };

  return (
    <section className="ds-alert tone-warning" role="alert" data-testid="conflict-callout">
      <i aria-hidden="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
          <path d="M12 3 22 20H2L12 3Z" />
          <path d="M12 9v5m0 3h.01" />
        </svg>
      </i>
      <div>
        <strong>Conflicting information needs review</strong>
        <ul className="ds-list">
          {conflicts.map((conflict, index) => (
            <li key={`${conflict?.field ?? "conflict"}-${index}`} data-testid="conflict-item">
              <b>{conflict?.field ?? "Detail"}:</b> {conflict?.message ?? "Check this supplied detail."}
            </li>
          ))}
        </ul>
        {typeof onCorrect === "function" ? (
          <button type="button" className="ds-btn secondary" data-testid="conflict-correct" onClick={handleCorrect}>
            Correct prospect details
          </button>
        ) : null}
      </div>
    </section>
  );
}
