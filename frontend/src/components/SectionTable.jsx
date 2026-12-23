function displayValue(value) {
  if (value === null || value === undefined || value === "") return "—";
  return String(value);
}

export default function SectionTable({
  title,
  columns = [],
  rows = [],
  emptyMessage = "No data yet.",
  actionLabel,
  onAction,
  testId = "section-table",
}) {
  const safeRows = Array.isArray(rows) ? rows : [];
  const safeColumns = Array.isArray(columns) ? columns : [];

  const handleAction = () => {
    if (typeof onAction === "function") onAction();
  };

  return (
    <section className="ds-card" aria-label={title} data-testid={testId}>
      <div className="ds-card-head">
        <div className="ds-card-title">
          <div>
            <h2 className="ds-h3">{title}</h2>
          </div>
          {actionLabel && typeof onAction === "function" ? (
            <button type="button" className="ds-btn secondary" onClick={handleAction} data-testid={`${testId}-action`}>
              {actionLabel}
            </button>
          ) : null}
        </div>
      </div>
      <div className="ds-card-body flush">
        {safeRows.length === 0 ? (
          <div className="ds-empty" role="status" data-testid={`${testId}-empty`}>{emptyMessage}</div>
        ) : (
          <div className="ds-table-wrap">
            <table className="ds-table" data-testid={`${testId}-table`}>
              <thead>
                <tr>
                  {safeColumns.map((column) => (
                    <th scope="col" key={column.key}>
                      <span className="ds-th"><span>{column.label}</span></span>
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {safeRows.map((row, index) => (
                  <tr key={row?.id ?? `${testId}-row-${index}`} data-testid={`${testId}-row`}>
                    {safeColumns.map((column, columnIndex) => (
                      <td className={columnIndex === 0 ? "main" : ""} key={column.key}>
                        {column.render ? column.render(row) : displayValue(row?.[column.key])}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </section>
  );
}
