import { useCallback, useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { api } from "../services/api.js";
import ConflictCallout from "../components/ConflictCallout.jsx";
import DraftHistoryTimeline from "../components/DraftHistoryTimeline.jsx";
import EditProspectDialog from "../components/EditProspectDialog.jsx";
import ErrorState from "../components/ErrorState.jsx";
import LoadingSpinner from "../components/LoadingSpinner.jsx";

function formatDate(value) {
  if (!value) return "—";
  const date = new Date(value);
  return Number.isNaN(date.getTime())
    ? "—"
    : new Intl.DateTimeFormat(undefined, { dateStyle: "medium", timeStyle: "short" }).format(date);
}

function DetailValue({ label, value, testId }) {
  return (
    <div className="ds-detail-item" data-testid={testId}>
      <dt className="ds-muted">{label}</dt>
      <dd>{value === null || value === undefined || value === "" ? "—" : value}</dd>
    </div>
  );
}

export default function DraftDetailsPage() {
  const { draftId } = useParams();
  const navigate = useNavigate();
  const [draft, setDraft] = useState(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [attempt, setAttempt] = useState(0);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [saving, setSaving] = useState(false);
  const [actionError, setActionError] = useState("");
  const [generating, setGenerating] = useState(false);

  const loadDraft = useCallback(async (signal) => {
    setLoading(true);
    setLoadError("");
    try {
      const result = await api.getProspectDraft(draftId);
      if (!signal.aborted) setDraft(result);
    } catch (error) {
      if (!signal.aborted) setLoadError(error?.message || "Could not load this draft. Try again.");
    } finally {
      if (!signal.aborted) setLoading(false);
    }
  }, [draftId]);

  useEffect(() => {
    const controller = new AbortController();
    loadDraft(controller.signal);
    return () => controller.abort();
  }, [loadDraft, attempt]);

  const handleRetryLoad = () => setAttempt((current) => current + 1);
  const handleOpenEditor = () => {
    setActionError("");
    setDialogOpen(true);
  };
  const handleCloseEditor = () => setDialogOpen(false);

  const handleSaveChanges = async (values) => {
    setSaving(true);
    setActionError("");
    try {
      const updated = await api.updateProspectDraft(draftId, values);
      setDraft(updated);
      setDialogOpen(false);
    } catch (error) {
      setActionError(error?.message || "Changes could not be saved. Try again.");
      throw error;
    } finally {
      setSaving(false);
    }
  };

  const handleGenerate = async () => {
    setGenerating(true);
    setActionError("");
    try {
      const report = await api.generateReportFromDraft(draftId);
      if (report?.id !== null && report?.id !== undefined) {
        navigate(`/reports/${report.id}`);
      } else {
        setActionError("The report was generated, but could not be opened. Return to reports and open it from the list.");
      }
    } catch (error) {
      setActionError(error?.message || "The report could not be generated. Try again.");
    } finally {
      setGenerating(false);
    }
  };

  const handleDelete = async () => {
    if (!window.confirm("Discard this draft? This action cannot be undone.")) return;
    setActionError("");
    try {
      await api.deleteProspectDraft(draftId);
      navigate("/reports");
    } catch (error) {
      setActionError(error?.message || "The draft could not be discarded. Try again.");
    }
  };

  const handleBackToReports = () => navigate("/reports");

  if (loading) return <main className="ds-main"><div className="ds-page"><LoadingSpinner label="Loading draft…" /></div></main>;
  if (loadError) return <main className="ds-main"><div className="ds-page"><ErrorState message={loadError} onRetry={handleRetryLoad} /></div></main>;
  if (!draft) return <main className="ds-main"><div className="ds-page"><h1 className="ds-h1">Prospect draft</h1><div className="ds-empty">Nothing selected.</div></div></main>;

  return (
    <main className="ds-main">
      <div className="ds-page" data-testid="draft-details-page">
        <header className="ds-page-head">
          <div>
            <h1 className="ds-h1">Prospect draft</h1>
            <p className="ds-text ds-muted">Check the supplied details before generating an analysis.</p>
          </div>
          <div className="ds-actions">
            <button type="button" className="ds-btn secondary" onClick={handleOpenEditor} data-testid="draft-continue-editing">Continue editing</button>
            <button type="button" className="ds-btn primary" onClick={handleGenerate} disabled={generating} data-testid="draft-generate-report">
              {generating ? "Generating…" : "Generate report"}
            </button>
          </div>
        </header>

        {actionError ? <div className="ds-alert tone-danger" role="alert" data-testid="draft-action-error"><strong>{actionError}</strong></div> : null}
        <ConflictCallout conflicts={draft.conflicts_detected} onCorrect={handleOpenEditor} />

        <section className="ds-card" aria-label="Prospect details" data-testid="draft-prospect-details">
          <div className="ds-card-head">
            <div className="ds-card-title"><div><h2 className="ds-h3">Prospect details</h2></div></div>
          </div>
          <div className="ds-card-body">
            <dl className="ds-detail-grid">
              <DetailValue label="Company" value={draft.company_name} testId="draft-company" />
              <DetailValue label="Website" value={draft.company_website} testId="draft-website" />
              <DetailValue label="Industry" value={draft.industry_domain} testId="draft-industry" />
              <DetailValue label="Regions" value={draft.operating_regions} testId="draft-regions" />
              <DetailValue label="Contact" value={draft.contact_person} testId="draft-contact" />
              <DetailValue label="Known requirements" value={draft.known_business_requirements} testId="draft-known-requirements" />
              <DetailValue label="Instructions" value={draft.research_instructions} testId="draft-instructions" />
              <DetailValue label="Research depth" value={draft.research_depth} testId="draft-research-depth" />
              <DetailValue label="Status" value={draft.status} testId="draft-status" />
              <DetailValue label="Last updated" value={formatDate(draft.last_updated_at)} testId="draft-last-updated" />
            </dl>
          </div>
        </section>

        <section className="ds-card">
          <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">If entered details conflict</h2></div></div></div>
          <div className="ds-card-body">
            {Array.isArray(draft.conflicts_detected) && draft.conflicts_detected.length > 0 ? (
              <ConflictCallout conflicts={draft.conflicts_detected} onCorrect={handleOpenEditor} />
            ) : (
              <div className="ds-alert tone-warning" role="status">
                <i aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M12 3 22 20H2L12 3Z" /><path d="M12 9v5m0 3h.01" /></svg></i>
                <div><strong>Check conflicting details before generating</strong>No conflicting values are available to review right now. If supplied details disagree, compare them with the prospect’s original information, correct the input, then generate the report again.</div>
              </div>
            )}
            <button type="button" className="ds-btn secondary" onClick={handleOpenEditor} data-testid="draft-correct-details">Correct prospect details</button>
            <button type="button" className="ds-btn primary" onClick={handleGenerate} disabled={generating} data-testid="draft-generate-again">
              {generating ? "Generating…" : "Generate report again"}
            </button>
          </div>
        </section>

        <div className="ds-row between">
          <button type="button" className="ds-btn danger" onClick={handleDelete} data-testid="draft-discard">Discard draft</button>
          <button type="button" className="ds-btn ghost" onClick={handleBackToReports} data-testid="draft-back-to-reports">Back to reports</button>
        </div>

        <DraftHistoryTimeline draftId={draftId} />
        <EditProspectDialog
          open={dialogOpen}
          initialValues={draft}
          onClose={handleCloseEditor}
          onSave={handleSaveChanges}
          saving={saving}
          error={actionError}
        />
      </div>
    </main>
  );
}
