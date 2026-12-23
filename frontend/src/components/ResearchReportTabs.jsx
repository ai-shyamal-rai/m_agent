const REPORT_TABS = [
  "Overview",
  "Market",
  "Requirements",
  "Solutions and competitors",
  "Feasibility",
  "Recommendations",
  "Sources",
];

export default function ResearchReportTabs({ activeTab = "Overview", onTabChange }) {
  const handleTabChange = (tab) => {
    if (typeof onTabChange === "function") onTabChange(tab);
  };

  return (
    <div className="ds-tabs" role="tablist" aria-label="Research report sections" data-testid="research-report-tabs">
      {REPORT_TABS.map((tab) => (
        <button
          key={tab}
          type="button"
          role="tab"
          className={`ds-tab${activeTab === tab ? " active" : ""}`}
          aria-selected={activeTab === tab}
          onClick={() => handleTabChange(tab)}
          data-testid={`report-tab-${tab.toLocaleLowerCase().replaceAll(/[^a-z0-9]+/g, "-")}`}
        >
          {tab}
        </button>
      ))}
    </div>
  );
}
