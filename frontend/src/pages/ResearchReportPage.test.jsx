import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import ResearchReportPage from "./ResearchReportPage.jsx";

function jsonResponse(body, status = 200) {
  return {
    ok: status >= 200 && status < 300,
    status,
    headers: { get: () => "application/json" },
    json: async () => body,
  };
}

const ROUTER_FUTURE = { v7_startTransition: true, v7_relativeSplatPath: true };

const unexpectedRequest = (url) => new Error("Unexpected request: " + url);

const report = {
  id: 41,
  company_name: "Northstar Systems",
  company_website: "https://northstar.example",
  industry_domain: "Technology",
  operating_regions: "UAE",
  contact_person: "",
  known_business_requirements: "Review reporting workflows",
  research_instructions: "Focus on regional operations",
  research_depth: "standard",
  status: "complete",
  review_status: "none",
  source_status: "No verified sources available",
  conflicts_detected: [],
  created_at: "2025-01-10T09:00:00Z",
  last_updated_at: "2025-01-11T09:00:00Z",
  report_sections: {
    company_profile_topics: [
      {
        id: "profile-1",
        topic: "Company background and history",
        finding: "Unavailable in this app",
        evidence: "Unavailable",
        next_step: "Confirm with the prospect or an external source.",
      },
    ],
    industry_review_dimensions: [
      {
        id: "industry-1",
        topic: "Regional operating context",
        finding: "Requires external confirmation",
        evidence: "Unverified",
        next_step: "Confirm with a current external source.",
      },
    ],
    global_market_trends: [
      {
        id: "trend-1",
        scope: "Operating regions",
        topic: "Regional market context",
        finding: "No verified market figures are available.",
        evidence: "Unavailable",
        next_step: "Verify externally before relying on this finding.",
      },
    ],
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
  },
};

function renderReportPage() {
  return render(
    <MemoryRouter initialEntries={["/reports/41"]} future={ROUTER_FUTURE}>
      <Routes>
        <Route path="/reports/:reportId" element={<ResearchReportPage />} />
        <Route path="/reports" element={<h1>Research reports list</h1>} />
      </Routes>
    </MemoryRouter>,
  );
}

describe("ResearchReportPage", () => {
  beforeEach(async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async (url) => {
        if (url === "/api/research-reports/41") return jsonResponse(report);
        throw unexpectedRequest(url);
      }),
    );
  });

  afterEach(async () => {
    vi.unstubAllGlobals();
  });

  it("renders the fetched report details and profile topic", async () => {
    renderReportPage();

    expect(await screen.findByRole("heading", { name: "Research report" })).toBeInTheDocument();
    expect(screen.getByTestId("report-company")).toHaveTextContent("Northstar Systems");
    expect(screen.getByTestId("report-known-requirements")).toHaveTextContent("Review reporting workflows");

    const profileTable = screen.getByTestId("company-profile-topics-table");
    expect(within(profileTable).getByText("Company background and history")).toBeInTheDocument();
    expect(within(profileTable).getByText("Unavailable in this app")).toBeInTheDocument();
    expect(fetch).toHaveBeenCalledWith("/api/research-reports/41", expect.objectContaining({ headers: {} }));
  });

  it("shows regional findings after selecting the Market tab", async () => {
    const user = userEvent.setup();
    renderReportPage();

    await screen.findByRole("heading", { name: "Research report" });
    await user.click(screen.getByRole("tab", { name: "Market" }));

    const trendsTable = screen.getByTestId("global-market-trends-table");
    expect(within(trendsTable).getByText("Operating regions")).toBeInTheDocument();
    expect(within(trendsTable).getByText("Regional market context")).toBeInTheDocument();
    expect(within(trendsTable).getByText("No verified market figures are available.")).toBeInTheDocument();
  });

  it("saves a profile review status using the approved PATCH endpoint", async () => {
    const user = userEvent.setup();
    fetch.mockImplementation(async (url, options = {}) => {
      if (url === "/api/research-reports/41" && !options.method) return jsonResponse(report);
      if (url === "/api/research-reports/41/review-status" && options.method === "PATCH") {
        const updatedReport = {
          ...report,
          review_status: "company profile needs confirmation",
        };
        return jsonResponse(updatedReport);
      }
      throw unexpectedRequest(url);
    });
    renderReportPage();

    await screen.findByRole("heading", { name: "Research report" });
    await user.click(screen.getByTestId("company-profile-topics-action"));

    expect(await screen.findByTestId("report-review-status")).toHaveTextContent("company profile needs confirmation");
    const updateCall = fetch.mock.calls.find(([url, options]) =>
      url === "/api/research-reports/41/review-status" && options?.method === "PATCH",
    );
    expect(updateCall).toBeDefined();
    expect(JSON.parse(updateCall[1].body)).toEqual({
      review_status: "company profile needs confirmation",
    });
  });

  it("shows a server error and recovers when the user retries loading", async () => {
    fetch
      .mockImplementationOnce(async () => jsonResponse({ detail: "Report service is unavailable." }, 503))
      .mockImplementation(async (url) => {
        if (url === "/api/research-reports/41") return jsonResponse(report);
        throw unexpectedRequest(url);
      });
    const user = userEvent.setup();
    renderReportPage();

    expect(await screen.findByRole("alert")).toHaveTextContent("Report service is unavailable.");
    await user.click(screen.getByRole("button", { name: "Retry" }));

    expect(await screen.findByRole("heading", { name: "Research report" })).toBeInTheDocument();
    expect(screen.getByTestId("report-company")).toHaveTextContent("Northstar Systems");
  });
});
