import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import DraftDetailsPage from "./DraftDetailsPage.jsx";

function jsonResponse(body, status = 200) {
  return {
    ok: status >= 200 && status < 300,
    status,
    headers: { get: () => "application/json" },
    json: async () => body,
  };
}

const draft = {
  id: 7,
  company_name: "Northstar Systems",
  company_website: "https://northstar.example",
  industry_domain: "Technology",
  operating_regions: "UAE",
  contact_person: null,
  known_business_requirements: "Review reporting workflows",
  research_instructions: "Focus on regional operations",
  research_depth: "standard",
  status: "draft",
  conflicts_detected: [],
  created_at: "2025-01-10T09:00:00Z",
  last_updated_at: "2025-01-11T09:00:00Z",
};

describe("DraftDetailsPage", () => {
  beforeEach(async () => {
    vi.stubGlobal("fetch", vi.fn(async (url) => {
      if (url === "/api/prospect-drafts/7") return jsonResponse(draft);
      if (url === "/api/prospect-drafts/7/activity") {
        return jsonResponse([{
          id: 12,
          draft_id: 7,
          title: "Draft created",
          text: "Prospect draft created for Northstar Systems",
          created_at: "2025-01-10T09:00:00Z",
        }]);
      }
      throw new Error(`Unexpected request: ${url}`);
    }));
  });

  afterEach(async () => {
    vi.unstubAllGlobals();
  });

  it("shows the saved draft details and its fetched activity", async () => {
    render(
      <MemoryRouter initialEntries={["/drafts/7"]} future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <Routes>
          <Route path="/drafts/:draftId" element={<DraftDetailsPage />} />
        </Routes>
      </MemoryRouter>,
    );

    expect(await screen.findByRole("heading", { name: "Prospect draft" })).toBeInTheDocument();
    expect(screen.getByTestId("draft-company")).toHaveTextContent("Northstar Systems");
    expect(screen.getByTestId("draft-known-requirements")).toHaveTextContent("Review reporting workflows");
    expect(await screen.findByTestId("draft-history-event")).toHaveTextContent("Draft created");
    expect(fetch).toHaveBeenCalledWith("/api/prospect-drafts/7", expect.objectContaining({ headers: {} }));
  });

  it("opens the edit form with the current draft values", async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter initialEntries={["/drafts/7"]} future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <Routes>
          <Route path="/drafts/:draftId" element={<DraftDetailsPage />} />
        </Routes>
      </MemoryRouter>,
    );

    await screen.findByRole("heading", { name: "Prospect draft" });
    await user.click(screen.getByRole("button", { name: "Continue editing" }));

    expect(await screen.findByRole("dialog", { name: "Edit prospect details" })).toBeInTheDocument();
    expect(screen.getByTestId("edit-company-name")).toHaveValue("Northstar Systems");
    expect(screen.getByTestId("edit-known-requirements")).toHaveValue("Review reporting workflows");
  });
});
