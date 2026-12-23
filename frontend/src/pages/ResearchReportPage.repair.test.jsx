import { beforeEach, describe, expect, it, vi } from "vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import { MemoryRouter, Route, Routes } from "react-router-dom";

const { reportPageApi } = vi.hoisted(() => ({
  reportPageApi: { getResearchReport: vi.fn() },
}));

vi.mock("../services/api.js", () => ({ api: reportPageApi }));

import ResearchReportPage from "./ResearchReportPage.jsx";

const report = {
  id: 42,
  company_name: "Example prospect",
  company_website: null,
  industry_domain: null,
  operating_regions: null,
  contact_person: null,
  known_business_requirements: null,
  research_instructions: null,
  research_depth: "standard",
  status: "complete",
  review_status: "none",
  source_status: "No verified sources available",
  last_updated_at: "2025-01-01T12:00:00Z",
  conflicts_detected: [],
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

function renderReportPage() {
  return render(
    <MemoryRouter initialEntries={["/reports/42"]} future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <Routes>
        <Route path="/reports/:reportId" element={<ResearchReportPage />} />
      </Routes>
    </MemoryRouter>,
  );
}

describe("ResearchReportPage design sections", () => {
  beforeEach(async () => {
    reportPageApi.getResearchReport.mockReset();
    reportPageApi.getResearchReport.mockResolvedValue(report);
  });

  it("shows the required section headings, empty states, and review labels", async () => {
    renderReportPage();
    await screen.findByRole("heading", { name: "Research report" });

    fireEvent.click(screen.getByRole("button", { name: "Market" }));
    expect(screen.getByRole("heading", { name: "Industry context and market trends" })).toBeTruthy();
    expect(screen.getByRole("button", { name: "Check industry assumptions" })).toBeTruthy();

    fireEvent.click(screen.getByRole("button", { name: "Requirements" }));
    expect(screen.getByRole("heading", { name: "Known needs and inferred opportunities" })).toBeTruthy();
    expect(screen.getByText("No client requirements were provided.")).toBeTruthy();
    expect(screen.getByRole("button", { name: "Mark challenges for confirmation" })).toBeTruthy();

    fireEvent.click(screen.getByRole("button", { name: "Solutions and competitors" }));
    expect(screen.getByRole("heading", { name: "Solution options and competitor evidence" })).toBeTruthy();
    expect(screen.getByText("No client-specific solution recommendation")).toBeTruthy();
    expect(screen.getByText("No verified competitor data")).toBeTruthy();
    expect(screen.getByRole("button", { name: "Mark competitor claims for verification" })).toBeTruthy();

    fireEvent.click(screen.getByRole("button", { name: "Feasibility" }));
    expect(screen.getByRole("heading", { name: "Feasibility, risks, and information gaps" })).toBeTruthy();
  });
});
