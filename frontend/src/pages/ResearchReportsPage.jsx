import { useCallback, useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../services/api.js";
import AccessLimitDialog from "../components/AccessLimitDialog.jsx";
import ReportsTable from "../components/ReportsTable.jsx";
import ErrorState from "../components/ErrorState.jsx";
import LoadingSpinner from "../components/LoadingSpinner.jsx";

const EMPTY_STATS = { drafts: 0, in_progress: 0, complete: 0, needs_attention: 0 };

export default function ResearchReportsPage() {
  const navigate = useNavigate();
  const [reports, setReports] = useState([]);
  const [stats, setStats] = useState(EMPTY_STATS);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [actionError, setActionError] = useState("");
  const [attempt, setAttempt] = useState(0);
  const [search, setSearch] = useState("");
  const [status, setStatus] = useState("");
  const [accessOpen, setAccessOpen] = useState(false);
  const [busyReportId, setBusyReportId] = useState(null);

  const loadPageData = useCallback(async (signal) => {
    setLoading(true);
    setError("");
    const results = await Promise.allSettled([
      api.listResearchReports({ q: search.trim(), status }),
      api.getReportStats(),
    ]);
    if (signal.aborted) return;

    const reportResult = results[0];
    const statsResult = results[1];
    if (reportResult.status === "fulfilled") {
      setReports(Array.isArray(reportResult.value?.items) ? reportResult.value.items : []);
    } else {
      setError(reportResult.reason?.message || "Could not load research reports. Try again.");
      setReports([]);
      if (reportResult.reason?.status === 401) setAccessOpen(true);
    }
    if (statsResult.status === "fulfilled") {
      setStats({ ...EMPTY_STATS, ...(statsResult.value || {}) });
    } else if (statsResult.reason?.status === 401) {
      setAccessOpen(true);
    }
    setLoading(false);
  }, [search, status]);

  useEffect(() => {
    const controller = new AbortController();
    loadPageData(controller.signal);
    return () => controller.abort();
  }, [loadPageData, attempt]);

  const handleRetryLoad = () => setAttempt((current) => current + 1);
  const handleOpenReport = (reportId) => navigate(`/reports/${reportId}`);
  const handleSearchChange = (value) => setSearch(value);
  const handleStatusChange = (value) => setStatus(value);

  const handleDeleteReport = async (reportId) => {
    if (!window.confirm("Delete this research report? This action cannot be undone.")) return;
    setActionError("");
    try {
      await api.deleteResearchReport(reportId);
      setReports((current) => current.filter((report) => report.id !== reportId));
      setAttempt((current) => current + 1);
    } catch (requestError) {
      setActionError(requestError?.message || "The report could not be deleted. Try again.");
      if (requestError?.status === 401) setAccessOpen(true);
    }
  };

  const handleRetryReport = async (reportId) => {
    setBusyReportId(reportId);
    setActionError("");
    try {
      await api.generateResearchReport(reportId);
      navigate(`/reports/${reportId}`);
    } catch (requestError) {
      setActionError(requestError?.message || "The report could not be generated. Try again.");
      if (requestError?.status === 401) setAccessOpen(true);
      setAttempt((current) => current + 1);
    } finally {
      setBusyReportId(null);
    }
  };

  const handleNewAnalysis = () => navigate("/");
  const handleCloseAccess = () => setAccessOpen(false);

  return (
    <main className="ds-main">
      <div className="ds-page" data-testid="research-reports-page">
        <header className="ds-page-head">
          <div>
            <h1 className="ds-h1">Research reports</h1>
            <p className="ds-text ds-muted">Open a report, continue a draft, or start a prospect analysis.</p>
          </div>
          <div className="ds-actions">
            <button type="button" className="ds-btn primary" onClick={handleNewAnalysis} data-testid="new-prospect-analysis">
              New prospect analysis
            </button>
          </div>
        </header>

        <div className="ds-stats tiles" aria-label="Report status counts" data-testid="report-stats">
          <div className="ds-stat tone-primary"><div className="ds-stat-top"><span className="ds-stat-label">Drafts</span><i className="ds-tile" aria-hidden="true" /></div><div className="ds-stat-value">{loading ? "—" : stats.drafts ?? 0}</div><div className="ds-stat-foot"><span /></div></div>
          <div className="ds-stat tone-success"><div className="ds-stat-top"><span className="ds-stat-label">Complete</span><i className="ds-tile" aria-hidden="true" /></div><div className="ds-stat-value">{loading ? "—" : stats.complete ?? 0}</div><div className="ds-stat-foot"><span /></div></div>
          <div className="ds-stat tone-warning"><div className="ds-stat-top"><span className="ds-stat-label">Needs attention</span><i className="ds-tile" aria-hidden="true" /></div><div className="ds-stat-value">{loading ? "—" : stats.needs_attention ?? 0}</div><div className="ds-stat-foot"><span /></div></div>
        </div>

        {actionError ? <div className="ds-alert tone-danger" role="alert" data-testid="report-action-error"><strong>{actionError}</strong></div> : null}
        <section className="ds-card">
          <div className="ds-card-head">
            <div className="ds-card-title"><div><h2 className="ds-h3">Reports and requests</h2><p className="ds-muted">Status shows whether a request is a draft, in progress, complete, or needs attention.</p></div></div>
          </div>
          <div className="ds-card-body flush">
            {loading ? <LoadingSpinner label="Loading reports…" /> : null}
            {!loading && error ? <ErrorState message={error} onRetry={handleRetryLoad} /> : null}
            {!loading && !error ? (
              <ReportsTable
                reports={reports}
                total={reports.length}
                onOpen={handleOpenReport}
                onRetry={handleRetryReport}
                onDelete={handleDeleteReport}
                onSearchChange={handleSearchChange}
                onStatusChange={handleStatusChange}
              />
            ) : null}
            {busyReportId !== null ? <p className="ds-muted" role="status" data-testid="retry-generating">Generating…</p> : null}
          </div>
        </section>

        <section className="ds-card">
          <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">Report access</h2></div></div></div>
          <div className="ds-card-body">
            <div className="ds-alert tone-warning" role="note">
              <i aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M12 3 22 20H2L12 3Z" /><path d="M12 9v5m0 3h.01" /></svg></i>
              <div><strong>This workspace does not enforce report permissions.</strong>There is no sign-in or access control in this app. Do not enter confidential prospect details here unless access is restricted outside the app.</div>
            </div>
            <button type="button" className="ds-btn secondary" onClick={() => setAccessOpen(true)} data-testid="review-access-limitation">Review access limitation</button>
          </div>
        </section>
      </div>
      <AccessLimitDialog open={accessOpen} onClose={handleCloseAccess} />
    </main>
  );
}
