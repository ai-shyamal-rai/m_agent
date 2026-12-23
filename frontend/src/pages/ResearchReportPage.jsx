import { useCallback, useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { api } from "../services/api.js";
import AccessLimitDialog from "../components/AccessLimitDialog.jsx";
import ConflictCallout from "../components/ConflictCallout.jsx";
import EditProspectDialog from "../components/EditProspectDialog.jsx";
import ErrorState from "../components/ErrorState.jsx";
import LoadingSpinner from "../components/LoadingSpinner.jsx";
import ResearchReportTabs from "../components/ResearchReportTabs.jsx";
import SectionTable from "../components/SectionTable.jsx";

const EMPTY_SECTIONS = {
  company_profile_topics: [],
  industry_review_dimensions: [],
  global_market_trends: [],
  inferred_requirements: [],
  business_challenges: [],
  solution_assessments: [],
  competitor_review_dimensions: [],
  feasibility_dimensions: [],
  feasibility_dependencies: [],
  risk_review_items: [],
  opportunity_areas: [],
  final_assessment: null,
  recommendations: [],
};

function formatDate(value) {
  if (!value) return "—";
  const date = new Date(value);
  return Number.isNaN(date.getTime())
    ? "—"
    : new Intl.DateTimeFormat(undefined, { dateStyle: "medium", timeStyle: "short" }).format(date);
}

function DetailValue({ label, value, testId }) {
  return <div className="ds-detail-item" data-testid={testId}><dt className="ds-muted">{label}</dt><dd>{value === null || value === undefined || value === "" ? "—" : value}</dd></div>;
}

const valueColumn = (key, label) => ({ key, label });
const opportunityGridStyle = { "--cols": 2 };

export default function ResearchReportPage() {
  const { reportId } = useParams();
  const navigate = useNavigate();
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [attempt, setAttempt] = useState(0);
  const [activeTab, setActiveTab] = useState("Overview");
  const [dialogOpen, setDialogOpen] = useState(false);
  const [saving, setSaving] = useState(false);
  const [generating, setGenerating] = useState(false);
  const [actionError, setActionError] = useState("");
  const [accessOpen, setAccessOpen] = useState(false);

  const loadReport = useCallback(async (signal) => {
    setLoading(true);
    setLoadError("");
    try {
      const result = await api.getResearchReport(reportId);
      if (!signal.aborted) setReport(result);
    } catch (error) {
      if (!signal.aborted) {
        setLoadError(error?.message || "Could not load this research report. Try again.");
        if (error?.status === 401) setAccessOpen(true);
      }
    } finally {
      if (!signal.aborted) setLoading(false);
    }
  }, [reportId]);

  useEffect(() => {
    const controller = new AbortController();
    loadReport(controller.signal);
    return () => controller.abort();
  }, [loadReport, attempt]);

  const handleRetryLoad = () => setAttempt((current) => current + 1);
  const handleOpenEditor = () => {
    setActionError("");
    setDialogOpen(true);
  };
  const handleCloseEditor = () => setDialogOpen(false);
  const handleBackToReports = () => navigate("/reports");

  const handleSaveChanges = async (values) => {
    setSaving(true);
    setActionError("");
    try {
      const updated = await api.updateResearchReport(reportId, values);
      setReport(updated);
      setDialogOpen(false);
    } catch (error) {
      setActionError(error?.message || "Changes could not be saved. Try again.");
      if (error?.status === 401) setAccessOpen(true);
      throw error;
    } finally {
      setSaving(false);
    }
  };

  const handleGenerate = async () => {
    setGenerating(true);
    setActionError("");
    try {
      const updated = await api.generateResearchReport(reportId);
      setReport(updated);
    } catch (error) {
      setActionError(error?.message || "The report could not be generated. Try again.");
      if (error?.status === 401) setAccessOpen(true);
    } finally {
      setGenerating(false);
    }
  };

  const handleDelete = async () => {
    if (!window.confirm("Delete this research report? This action cannot be undone.")) return;
    setActionError("");
    try {
      await api.deleteResearchReport(reportId);
      navigate("/reports");
    } catch (error) {
      setActionError(error?.message || "The report could not be deleted. Try again.");
      if (error?.status === 401) setAccessOpen(true);
    }
  };

  const handleReviewStatus = async (review_status) => {
    setActionError("");
    try {
      const updated = await api.updateReviewStatus(reportId, review_status);
      setReport(updated);
    } catch (error) {
      setActionError(error?.message || "The review status could not be updated. Try again.");
      if (error?.status === 401) setAccessOpen(true);
    }
  };

  const handleTabChange = (tab) => setActiveTab(tab);
  const handleCorrectConflict = () => handleOpenEditor();
  const handleCloseAccess = () => setAccessOpen(false);

  const sections = report?.report_sections || EMPTY_SECTIONS;
  const list = (key) => Array.isArray(sections[key]) ? sections[key] : [];
  const renderTable = (title, rows, columns, testId, actionLabel, reviewStatus) => (
    <SectionTable
      title={title}
      rows={rows}
      columns={columns}
      testId={testId}
      actionLabel={actionLabel}
      onAction={reviewStatus ? () => handleReviewStatus(reviewStatus) : undefined}
    />
  );

  const overview = (
    <>
      <section className="ds-card" aria-label="Prospect overview" data-testid="prospect-overview">
        <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">Prospect overview</h2><p className="ds-muted">Supplied details are separate from AI-generated or unverified analysis.</p></div></div></div>
        <div className="ds-card-body">
          <dl className="ds-detail-grid">
            <DetailValue label="Company" value={report.company_name} testId="report-company" />
            <DetailValue label="Website" value={report.company_website} testId="report-website" />
            <DetailValue label="Industry" value={report.industry_domain} testId="report-industry" />
            <DetailValue label="Operating regions" value={report.operating_regions} testId="report-regions" />
            <DetailValue label="Contact" value={report.contact_person} testId="report-contact" />
            <DetailValue label="Known requirements" value={report.known_business_requirements} testId="report-known-requirements" />
            <DetailValue label="Research depth" value={report.research_depth} testId="report-research-depth" />
            <DetailValue label="Report status" value={report.status} testId="report-status" />
            <DetailValue label="Last updated" value={formatDate(report.last_updated_at)} testId="report-last-updated" />
            <DetailValue label="Review status" value={report.review_status === "none" ? "—" : report.review_status} testId="report-review-status" />
          </dl>
          <span className="ds-badge tone-info">Supplied in the app</span>
          <span className="ds-badge tone-warning">AI-generated or unverified</span>
          {report.research_instructions ? <p className="ds-text"><strong>Instructions:</strong> {report.research_instructions}</p> : null}
        </div>
      </section>
      {renderTable("What is known about this prospect?", list("company_profile_topics"), [
        valueColumn("topic", "Profile topic"), valueColumn("finding", "What is available"), valueColumn("evidence", "Evidence status"), valueColumn("next_step", "Next step"),
      ], "company-profile-topics", "Mark profile for confirmation", "company profile needs confirmation")}
      <p className="ds-text">Company background and history; products and services; business model; target customers; operations and locations; company size; publicly available financial information; recent developments; partnerships; business activities; digital presence; and technology adoption. Treat generated company-specific claims as unverified unless confirmed.</p>
    </>
  );

  const market = (
    <>
      <h2 className="ds-h3">Industry context and market trends</h2>
      {renderTable("Industry analysis", list("industry_review_dimensions"), [
        valueColumn("topic", "Analysis topic"), valueColumn("finding", "Finding"), valueColumn("evidence", "Evidence status"), valueColumn("next_step", "Next step"),
      ], "industry-review", "Mark industry analysis for confirmation", "industry analysis needs confirmation")}
      {renderTable("Global market trends", list("global_market_trends"), [
        valueColumn("scope", "Scope"), valueColumn("topic", "Market topic"), valueColumn("finding", "Finding"), valueColumn("evidence", "Evidence status"), valueColumn("next_step", "Next step"),
      ], "global-market-trends", "Mark trends for external verification", "market trends need external verification")}
      <p className="ds-muted">Market size and growth figures are not supplied unless stated in the entered details. Findings are unverified; confirm current regional context externally.</p>
    </>
  );

  const requirements = (
    <>
      <section className="ds-card" aria-label="Known needs and inferred opportunities" data-testid="known-requirements-card">
        <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">Known needs and inferred opportunities</h2></div></div></div>
        <div className="ds-card-body">
          <p className="ds-text">{report.known_business_requirements || "No client requirements were provided."}</p>
          <span className="ds-badge tone-info">Known requirements supplied in the app</span>
        </div>
      </section>
      {renderTable("AI-inferred requirements", list("inferred_requirements"), [
        valueColumn("topic", "Potential requirement"), valueColumn("basis", "Basis"), valueColumn("status", "Status"), valueColumn("next_step", "Next step"),
      ], "inferred-requirements", "Mark requirements for confirmation", "requirements need confirmation")}
      {renderTable("Potential business challenges", list("business_challenges"), [
        valueColumn("topic", "Potential challenge"), valueColumn("basis", "Basis"), valueColumn("status", "Status"), valueColumn("next_step", "Next step"),
      ], "business-challenges")}
      {list("business_challenges").length === 0 ? <p className="ds-empty" data-testid="no-business-challenges">No data yet</p> : null}
      <button type="button" className="ds-btn secondary" onClick={() => handleReviewStatus("business challenges need confirmation")} data-testid="mark-challenges-for-confirmation">Mark challenges for confirmation</button>
      <button type="button" className="ds-btn secondary" onClick={handleOpenEditor} data-testid="correct-requirements">Add or correct prospect requirements</button>
    </>
  );

  const solutions = (
    <>
      <h2 className="ds-h3">Solution options and competitor evidence</h2>
      {renderTable("Solution assessments", list("solution_assessments"), [
        valueColumn("option_type", "Option type"), valueColumn("recommendation", "Recommendation"), valueColumn("suitability", "Suitability"), valueColumn("advantages", "Advantages"), valueColumn("limitations", "Limitations"), valueColumn("assumptions", "Assumptions"), valueColumn("evidence", "Evidence status"),
      ], "solution-assessments", "Mark suitability and assumptions for review", "solution suitability and assumptions need review")}
      {list("solution_assessments").length === 0 ? <p className="ds-empty" data-testid="no-solution-recommendation">No client-specific solution recommendation</p> : null}
      {renderTable("Competitor review", list("competitor_review_dimensions"), [
        valueColumn("comparison_area", "Comparison area"), valueColumn("finding", "Finding"), valueColumn("status", "Evidence status"), valueColumn("next_step", "Next step"),
      ], "competitor-review")}
      {list("competitor_review_dimensions").length === 0 ? <p className="ds-empty" data-testid="no-competitor-data">No verified competitor data</p> : null}
      <p className="ds-text">Competitor claims need external verification.</p>
      {renderTable("Business opportunities", list("opportunity_areas"), [
        valueColumn("name", "Opportunity area"), valueColumn("status", "Confirmation status"), valueColumn("priority", "Priority"), valueColumn("note", "Review note"),
      ], "opportunity-areas")}
      {list("opportunity_areas").length > 0 ? (
        <section className="ds-card" aria-label="Opportunity notes" data-testid="opportunity-cards">
          <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">Business opportunities</h2></div></div></div>
          <div className="ds-card-body"><div className="ds-grid equal" style={opportunityGridStyle}>{list("opportunity_areas").map((item, index) => <article className="ds-card" key={item?.id ?? "opportunity-" + index}><div className="ds-card-body"><h3 className="ds-h3">{item?.name ?? "Opportunity"}</h3><p className="ds-text">{item?.note ?? "—"}</p><span className="ds-badge tone-warning">{item?.status ?? "Needs confirmation"}</span><span className="ds-badge tone-neutral">{item?.priority ?? "Unranked"}</span></div></article>)}</div></div>
        </section>
      ) : null}
    </>
  );

  const feasibility = (
    <>
      <h2 className="ds-h3">Feasibility, risks, and information gaps</h2>
      {renderTable("Feasibility assessment", list("feasibility_dimensions"), [
        valueColumn("dimension", "Dimension"), valueColumn("assessment", "Assessment"), valueColumn("assumptions", "Assumptions"), valueColumn("information_gap", "Information gap"),
      ], "feasibility-dimensions")}
      {renderTable("Feasibility dependencies", list("feasibility_dependencies"), [
        valueColumn("dependency", "Dependency"), valueColumn("finding", "What is known"), valueColumn("status", "Status"), valueColumn("next_step", "Next step"),
      ], "feasibility-dependencies")}
      {renderTable("Risks and challenges", list("risk_review_items"), [
        valueColumn("risk_area", "Risk or challenge area"), valueColumn("finding", "Assessment"), valueColumn("status", "Evidence status"), valueColumn("next_step", "Next step"),
      ], "risk-review")}
    </>
  );

  const recommendations = (
    <>
      <section className="ds-card" aria-label="Final assessment" data-testid="final-assessment">
        <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">Final assessment</h2></div></div></div>
        <div className="ds-card-body">
          {sections.final_assessment ? <dl className="ds-detail-grid"><DetailValue label="Assessment" value={sections.final_assessment.summary} testId="assessment-summary" /><DetailValue label="Limitations" value={sections.final_assessment.limitations} testId="assessment-limitations" /><DetailValue label="Assumptions" value={sections.final_assessment.assumptions} testId="assessment-assumptions" /><DetailValue label="Unknowns" value={sections.final_assessment.unknowns} testId="assessment-unknowns" /></dl> : <div className="ds-empty">No assessment available yet.</div>}
          <span className="ds-badge tone-warning">Unverified analysis; not an approved proposal</span>
        </div>
      </section>
      {renderTable("Recommendations for business-team review", list("recommendations"), [
        valueColumn("recommendation", "Recommendation"), valueColumn("basis", "Basis"), valueColumn("status", "Status"),
      ], "recommendations")}
      <p className="ds-text">Recommendations are for internal business-team review and are not client-approved proposals.</p>
    </>
  );

  const sources = (
    <section className="ds-card" aria-label="Research sources" data-testid="research-sources">
      <div className="ds-card-head"><div className="ds-card-title"><div><h2 className="ds-h3">Research sources</h2></div></div></div>
      <div className="ds-card-body">
        <div className="ds-alert tone-warning" role="note"><i aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M12 3 22 20H2L12 3Z" /><path d="M12 9v5m0 3h.01" /></svg></i><div><strong>{report.source_status || "No verified sources available"}</strong>No verified sources are available in this app. Claims requiring current confirmation need external verification; no source links or publication dates are provided.</div></div>
      </div>
    </section>
  );

  const tabContent = {
    Overview: overview,
    Market: market,
    Requirements: requirements,
    "Solutions and competitors": solutions,
    Feasibility: feasibility,
    Recommendations: recommendations,
    Sources: sources,
  };

  return (
    <main className="ds-main">
      <div className="ds-page" data-testid="research-report-page">
        <header className="ds-page-head">
          <div><h1 className="ds-h1">Research report</h1><p className="ds-text ds-muted">Review the findings, assumptions, and gaps before using them.</p></div>
          {report ? <div className="ds-actions">
            <button type="button" className="ds-btn secondary" onClick={handleOpenEditor} data-testid="edit-prospect-details">Edit prospect details</button>
            <button type="button" className="ds-btn primary" onClick={handleGenerate} disabled={generating} data-testid="regenerate-analysis">{generating ? "Generating…" : "Regenerate analysis"}</button>
            <button type="button" className="ds-btn danger" onClick={handleDelete} data-testid="delete-research-report">Delete report</button>
            <button type="button" className="ds-btn ghost" onClick={handleBackToReports} data-testid="back-to-reports">Back to reports</button>
          </div> : null}
        </header>

        {loading ? <LoadingSpinner label="Loading research report…" /> : null}
        {!loading && loadError ? <ErrorState message={loadError} onRetry={handleRetryLoad} /> : null}
        {!loading && !loadError && report && (<>
          {actionError ? <div className="ds-alert tone-danger" role="alert" data-testid="report-action-error"><strong>{actionError}</strong>{report.status === "needs_attention" || generating === false ? <button type="button" className="ds-btn secondary" onClick={handleGenerate} disabled={generating} data-testid="retry-generation">Retry generation</button> : null}</div> : null}
          <div className="ds-alert tone-warning" role="note" data-testid="unverified-report-notice"><i aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M12 3 22 20H2L12 3Z" /><path d="M12 9v5m0 3h.01" /></svg></i><div><strong>AI-assisted analysis is unverified</strong>The report uses details entered in the app. Live research and source verification are unavailable. Validate current or company-specific claims outside the app before relying on them.</div></div>
          <ConflictCallout conflicts={report.conflicts_detected} onCorrect={handleCorrectConflict} />
          <ResearchReportTabs activeTab={activeTab} onTabChange={handleTabChange} />
          <div className="ds-tab-body" role="tabpanel" data-testid="report-tab-content">{tabContent[activeTab] ?? overview}</div>
          <EditProspectDialog open={dialogOpen} initialValues={report} onClose={handleCloseEditor} onSave={handleSaveChanges} saving={saving} error={actionError} />
        </>)}
      </div>
      <AccessLimitDialog open={accessOpen} onClose={handleCloseAccess} />
    </main>
  );
}

