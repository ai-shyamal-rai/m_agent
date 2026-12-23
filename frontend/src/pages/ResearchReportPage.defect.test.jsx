import { fireEvent, render, screen } from "@testing-library/react";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { describe, expect, it, vi } from "vitest";
import ResearchReportPage from "./ResearchReportPage.jsx";

const { mockGetResearchReport } = vi.hoisted(() => ({
  mockGetResearchReport: vi.fn(),
}));

vi.mock("../services/api.js", () => ({
  api: {
    getResearchReport: mockGetResearchReport,
  },
}));

const report = {
  id: 12,
  company_name: "Northwind",
  company_website: null,
  industry_domain: "Technology",
  operating_regions: "Global",
  contact_person: null,
  known_business_requirements: "Improve reporting",
  research_instructions: null,
  research_depth: "standard",
  status: "complete",
  review_status: "none",
  source_status: "No verified sources available",
  conflicts_detected: [],
  created_at: "2025-01-01T00:00:00Z",
  last_updated_at: "2025-01-01T00:00:00Z",
  report_sections: {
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
  },
};

describe("ResearchReportPage design labels", () => {
  it("shows the industry confirmation action and supplied requirements label in their tabs", async () => {
    mockGetResearchReport.mockResolvedValue(report);

    render(
      <MemoryRouter initialEntries={["/reports/12"]} future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <Routes>
          <Route path="/reports/:reportId" element={<ResearchReportPage />} />
        </Routes>
      </MemoryRouter>,
    );

    await screen.findByRole("heading", { name: "Research report" });
    fireEvent.click(screen.getByRole("button", { name: "Market" }));
    expect(await screen.findByRole("button", { name: "Mark industry analysis for confirmation" })).toBeTruthy();

    fireEvent.click(screen.getByRole("button", { name: "Requirements" }));
    expect(await screen.findByText("Known requirements supplied in the app")).toBeTruthy();
  });
});
