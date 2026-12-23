import { useCallback, useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../services/api.js";
import AlertCard from "../components/AlertCard.jsx";
import ErrorState from "../components/ErrorState.jsx";
import LoadingSpinner from "../components/LoadingSpinner.jsx";
import ProspectForm from "../components/ProspectForm.jsx";

const EMPTY_STATS = { drafts: 0, in_progress: 0, complete: 0, needs_attention: 0 };

export default function ProspectProfilePage() {
  const navigate = useNavigate();
  const [stats, setStats] = useState(EMPTY_STATS);
  const [statsLoading, setStatsLoading] = useState(true);
  const [statsError, setStatsError] = useState("");
  const [statsAttempt, setStatsAttempt] = useState(0);
  const [saving, setSaving] = useState(false);
  const [successMessage, setSuccessMessage] = useState("");

  const loadStats = useCallback(async (signal) => {
    setStatsLoading(true);
    setStatsError("");
    try {
      const result = await api.getReportStats();
      if (!signal.aborted) setStats({ ...EMPTY_STATS, ...(result || {}) });
    } catch (error) {
      if (!signal.aborted) setStatsError(error?.message || "Could not load report counts. Try again.");
    } finally {
      if (!signal.aborted) setStatsLoading(false);
    }
  }, []);

  useEffect(() => {
    const controller = new AbortController();
    loadStats(controller.signal);
    return () => controller.abort();
  }, [loadStats, statsAttempt]);

  const handleRetryStats = () => setStatsAttempt((current) => current + 1);

  const handleSaveDraft = async (values) => {
    setSaving(true);
    setSuccessMessage("");
    try {
      const draft = await api.createProspectDraft(values);
      if (draft?.id === null || draft?.id === undefined) {
        throw new Error("The draft was saved but could not be opened. Try again from Research reports.");
      }
      navigate(`/drafts/${draft.id}`);
    } finally {
      setSaving(false);
    }
  };

  const handleStartResearch = async (values) => {
    setSaving(true);
    setSuccessMessage("");
    try {
      const report = await api.createResearchReport(values);
      if (report?.id === null || report?.id === undefined) {
        throw new Error("The request was saved but could not be opened. Open it from Research reports.");
      }
      navigate(`/reports/${report.id}`);
    } finally {
      setSaving(false);
    }
  };

  const hasReports = Number(stats.in_progress || 0) + Number(stats.complete || 0) + Number(stats.needs_attention || 0) > 0;

  return (
    <main className="ds-main">
      <div className="ds-page" data-testid="prospect-profile-page">
        <section className="ds-hero split">
          <div className="ds-hero-main">
            <h1 className="ds-hero-title">Prospect Profile</h1>
            <p className="ds-hero-text">
              {hasReports ? "Enter the details you know. Review the analysis before using it." : "No prospect reports are saved yet. Enter the details you know. Review the analysis before using it."}
            </p>
            <div className="ds-actions">
              <button type="button" className="ds-btn secondary" onClick={() => navigate("/reports")} data-testid="view-reports">
                View reports
              </button>
            </div>
          </div>
          <dl className="ds-hero-items" aria-label="Report counts" data-testid="prospect-report-counts">
            <div><dt>Drafts</dt><dd>{statsLoading ? "—" : stats.drafts ?? 0}</dd></div>
            <div><dt>In progress</dt><dd>{statsLoading ? "—" : stats.in_progress ?? 0}</dd></div>
            <div><dt>Needs attention</dt><dd>{statsLoading ? "—" : stats.needs_attention ?? 0}</dd></div>
          </dl>
        </section>

        {statsLoading ? <LoadingSpinner label="Loading report counts…" /> : null}
        {!statsLoading && statsError ? <ErrorState message={statsError} onRetry={handleRetryStats} /> : null}

        <div className="ds-wizard">
          <ol className="ds-steps" aria-label="Prospect analysis steps">
            <li className="current"><span><i>1</i><span>Company and region</span></span></li>
            <li><span><i>2</i><span>Known requirements</span></span></li>
            <li><span><i>3</i><span>Research instructions</span></span></li>
            <li><span><i>4</i><span>Check and send</span></span></li>
          </ol>
          <div className="ds-wizard-main">
            <h2 className="ds-h2">Company and region</h2>
            <p className="ds-text ds-muted">Enter a company name or website and the operating regions to focus the analysis.</p>
            <ProspectForm
              onSaveDraft={handleSaveDraft}
              onStartResearch={handleStartResearch}
              saving={saving}
              successMessage={successMessage}
            />
          </div>
        </div>

        <div className="ds-grid equal" style={{ "--cols": 2 }}>
          <section className="ds-card">
            <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">Research stays within the details you enter</h2></div></div></div>
            <div className="ds-card-body">
              <AlertCard tone="info" title="No live web research">
                The app does not browse, retrieve sources, or verify current company or market information. Treat generated claims as unverified and check them outside the app.
              </AlertCard>
            </div>
          </section>
          <section className="ds-card">
            <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">Missing company details</h2></div></div></div>
            <div className="ds-card-body">
              <AlertCard tone="warning" title="Enter a company name or website to start research.">
                Add either in the first step before saving a draft. If neither is available, add it before generating an analysis.
              </AlertCard>
            </div>
          </section>
        </div>
      </div>
    </main>
  );
}
