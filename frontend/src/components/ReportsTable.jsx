import { useMemo, useState } from "react";
import EmptyState from "./EmptyState.jsx";
import ErrorState from "./ErrorState.jsx";
import LoadingSpinner from "./LoadingSpinner.jsx";

const PAGE_SIZE = 10;

function formatDate(value) {
  if (!value) return "—";
  const date = new Date(value);
  return Number.isNaN(date.getTime())
    ? "—"
    : new Intl.DateTimeFormat(undefined, { dateStyle: "medium" }).format(date);
}

function statusLabel(status) {
  const labels = {
    in_progress: "In progress",
    complete: "Complete",
    needs_attention: "Needs attention",
  };
  return labels[status] ?? "Unknown";
}

function statusTone(status) {
  const tones = {
    in_progress: "tone-info",
    complete: "tone-success",
    needs_attention: "tone-warning",
  };
  return tones[status] ?? "tone-neutral";
}

export default function ReportsTable({
  reports = [],
  total,
  loading = false,
  error = "",
  onRetryLoad,
  onOpen,
  onRetry,
  onDelete,
  onSearchChange,
  onStatusChange,
}) {
  const [search, setSearch] = useState("");
  const [status, setStatus] = useState("");
  const [page, setPage] = useState(1);

  const visibleReports = useMemo(() => {
    const rows = Array.isArray(reports) ? reports : [];
    const filtered = rows.filter((report) => {
      const query = search.trim().toLocaleLowerCase();
      const matchesQuery = !query ||
        String(report?.company_name ?? "").toLocaleLowerCase().includes(query) ||
        String(report?.operating_regions ?? "").toLocaleLowerCase().includes(query);
      const matchesStatus = !status || report?.status === status;
      return matchesQuery && matchesStatus;
    });
    return filtered;
  }, [reports, search, status]);

  const pageCount = Math.max(1, Math.ceil(visibleReports.length / PAGE_SIZE));
  const currentPage = Math.min(page, pageCount);
  const pageReports = visibleReports.slice((currentPage - 1) * PAGE_SIZE, currentPage * PAGE_SIZE);

  const handleSearchChange = (event) => {
    const value = event.target.value;
    setSearch(value);
    setPage(1);
    if (typeof onSearchChange === "function") onSearchChange(value);
  };

  const handleStatusChange = (event) => {
    const value = event.target.value;
    setStatus(value);
    setPage(1);
    if (typeof onStatusChange === "function") onStatusChange(value);
  };

  const handleOpen = (reportId) => {
    if (typeof onOpen === "function") onOpen(reportId);
  };

  const handleRetry = (reportId) => {
    if (typeof onRetry === "function") onRetry(reportId);
  };

  const handleDelete = (reportId) => {
    if (typeof onDelete === "function") onDelete(reportId);
  };

  const handlePreviousPage = () => setPage((current) => Math.max(1, current - 1));
  const handleNextPage = () => setPage((current) => Math.min(pageCount, current + 1));

  return (
    <div data-testid="reports-table-region">
      <div className="ds-toolbar">
        <label className="ds-search" htmlFor="reports-search">
          <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
            <circle cx="10.8" cy="10.8" r="6.3" />
            <path d="m16 16 4.2 4.2" />
          </svg>
          <input
            className="ds-input"
            id="reports-search"
            type="search"
            placeholder="Search prospects"
            value={search}
            onChange={handleSearchChange}
            data-testid="reports-search"
          />
        </label>
        <label className="ds-sr-only" htmlFor="reports-status-filter">Filter by status</label>
        <select
          className="ds-select"
          id="reports-status-filter"
          value={status}
          onChange={handleStatusChange}
          data-testid="reports-status-filter"
        >
          <option value="">Any status</option>
          <option value="in_progress">In progress</option>
          <option value="complete">Complete</option>
          <option value="needs_attention">Needs attention</option>
        </select>
        <span className="ds-count" data-testid="reports-count">{total ?? visibleReports.length} results</span>
      </div>

      {loading ? <LoadingSpinner label="Loading reports…" /> : null}
      {!loading && error ? <ErrorState message={error} onRetry={onRetryLoad} /> : null}
      {!loading && !error && visibleReports.length === 0 ? (
        <EmptyState message="No reports yet. Create a prospect analysis to get started." />
      ) : null}
      {!loading && !error && visibleReports.length > 0 ? (
        <>
          <div className="ds-table-wrap">
            <table className="ds-table" data-testid="reports-table">
              <thead>
                <tr>
                  <th scope="col"><span className="ds-th"><span>Prospect</span></span></th>
                  <th scope="col"><span className="ds-th"><span>Status</span></span></th>
                  <th scope="col"><span className="ds-th"><span>Updated</span></span></th>
                  <th scope="col"><span className="ds-th"><span>Regions</span></span></th>
                  <th scope="col"><span className="ds-th"><span>Review</span></span></th>
                  <th scope="col"><span className="ds-sr-only">Actions</span></th>
                </tr>
              </thead>
              <tbody>
                {pageReports.map((report) => (
                  <tr key={report?.id} data-testid="report-row">
                    <td className="main">{report?.company_name ?? "—"}</td>
                    <td><span className={`ds-badge ${statusTone(report?.status)}`}>{statusLabel(report?.status)}</span></td>
                    <td>{formatDate(report?.last_updated_at)}</td>
                    <td>{report?.operating_regions ?? "—"}</td>
                    <td>{report?.review_status && report.review_status !== "none" ? report.review_status : "—"}</td>
                    <td>
                      <div className="ds-row-actions">
                        <button type="button" className="ds-btn secondary" onClick={() => handleOpen(report?.id)} data-testid="open-report">
                          Open report
                        </button>
                        {report?.status === "needs_attention" ? (
                          <button type="button" className="ds-btn secondary" onClick={() => handleRetry(report?.id)} data-testid="retry-report">
                            Review and retry
                          </button>
                        ) : null}
                        <button type="button" className="ds-btn ghost" onClick={() => handleDelete(report?.id)} data-testid="delete-report">
                          Delete report
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          {pageCount > 1 ? (
            <nav className="ds-pagination" aria-label="Report pages" data-testid="reports-pagination">
              <button type="button" className="ds-btn secondary" onClick={handlePreviousPage} disabled={currentPage === 1} data-testid="reports-previous-page">Previous</button>
              <span className="ds-muted" aria-live="polite">Page {currentPage} of {pageCount}</span>
              <button type="button" className="ds-btn secondary" onClick={handleNextPage} disabled={currentPage === pageCount} data-testid="reports-next-page">Next</button>
            </nav>
          ) : null}
        </>
      ) : null}
    </div>
  );
}
