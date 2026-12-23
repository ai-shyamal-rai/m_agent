import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import ProspectProfilePage from "./ProspectProfilePage.jsx";

const ROUTER_FUTURE = { v7_startTransition: true, v7_relativeSplatPath: true };
const EMPTY_COUNTS = { drafts: 0, in_progress: 0, complete: 0, needs_attention: 0 };
const COUNTS = { drafts: 2, in_progress: 1, complete: 3, needs_attention: 0 };
const CREATE_OPTIONS = { method: "POST" };

function jsonResponse(body, status) {
  const code = status === undefined ? 200 : status;
  return {
    ok: code >= 200 && code < 300,
    status: code,
    headers: { get: () => "application/json" },
    json: async () => body,
  };
}

const unexpected = (url) => new Error("Unexpected request: " + url);

function renderPage() {
  return render(
    <MemoryRouter initialEntries={["/"]} future={ROUTER_FUTURE}>
      <Routes>
        <Route path="/" element={<ProspectProfilePage />} />
        <Route path="/reports/:reportId" element={<h1>Research report opened</h1>} />
        <Route path="/drafts/:draftId" element={<h1>Prospect draft opened</h1>} />
      </Routes>
    </MemoryRouter>,
  );
}

function isCreate(url, options) {
  return url === "/api/research-reports" && options.method === "POST";
}

describe("ProspectProfilePage", () => {
  beforeEach(async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async (url) => {
        if (url === "/api/research-reports/stats") return jsonResponse(COUNTS, 200);
        throw unexpected(url);
      }),
    );
  });

  afterEach(async () => {
    vi.unstubAllGlobals();
  });

  it("shows the page, fetched report counts, and controlled intake fields with standard depth", async () => {
    const user = userEvent.setup();
    renderPage();

    expect(await screen.findByRole("heading", { name: "Prospect Profile" })).toBeInTheDocument();
    expect(await screen.findByTestId("prospect-report-counts")).toHaveTextContent("2");
    expect(screen.getByTestId("prospect-report-counts")).toHaveTextContent("1");
    expect(screen.getByTestId("research-depth")).toHaveValue("standard");

    await user.type(screen.getByTestId("company-name"), "Northstar Systems");
    await user.type(screen.getByTestId("company-website"), "https://northstar.example");
    await user.type(screen.getByTestId("industry-domain"), "Technology");
    await user.type(screen.getByTestId("operating-regions"), "UAE");
    await user.type(screen.getByTestId("known-business-requirements"), "Review reporting workflows");
    await user.type(screen.getByTestId("research-instructions"), "Focus on regional operations");

    expect(screen.getByTestId("company-name")).toHaveValue("Northstar Systems");
    expect(screen.getByTestId("company-website")).toHaveValue("https://northstar.example");
    expect(screen.getByTestId("industry-domain")).toHaveValue("Technology");
    expect(screen.getByTestId("operating-regions")).toHaveValue("UAE");
    expect(screen.getByTestId("contact-person")).toHaveValue("");
    expect(screen.getByTestId("known-business-requirements")).toHaveValue("Review reporting workflows");
    expect(screen.getByTestId("research-instructions")).toHaveValue("Focus on regional operations");
  });

  it("shows a field-specific validation message and does not submit without a company identifier", async () => {
    const user = userEvent.setup();
    renderPage();

    expect(await screen.findByRole("heading", { name: "Prospect Profile" })).toBeInTheDocument();
    await user.click(screen.getByTestId("start-research"));

    expect(await screen.findByText("Enter a company name or website to continue.")).toBeInTheDocument();
    expect(fetch).not.toHaveBeenCalledWith(
      "/api/research-reports",
      expect.objectContaining(CREATE_OPTIONS),
    );
  });

  it("creates a report with the edited snake_case details and opens the returned report", async () => {
    const user = userEvent.setup();
    const created = { id: 41, company_name: "Northstar Systems", status: "in_progress", last_updated_at: "2025-01-11T09:00:00Z" };
    fetch.mockImplementation(async (url, options) => {
      const opts = options || {};
      if (url === "/api/research-reports/stats") return jsonResponse(EMPTY_COUNTS, 200);
      if (isCreate(url, opts)) return jsonResponse(created, 201);
      throw unexpected(url);
    });

    renderPage();
    expect(await screen.findByRole("heading", { name: "Prospect Profile" })).toBeInTheDocument();

    await user.type(screen.getByTestId("company-name"), "Northstar Systems");
    await user.type(screen.getByTestId("company-website"), "https://northstar.example");
    await user.type(screen.getByTestId("operating-regions"), "UAE");
    await user.click(screen.getByTestId("start-research"));

    expect(await screen.findByRole("heading", { name: "Research report opened" })).toBeInTheDocument();
    const createCall = fetch.mock.calls.find((call) => isCreate(call[0], call[1] || {}));
    expect(createCall).toBeDefined();
    expect(JSON.parse(createCall[1].body)).toEqual({
      company_name: "Northstar Systems",
      company_website: "https://northstar.example",
      industry_domain: "",
      operating_regions: "UAE",
      contact_person: "",
      known_business_requirements: "",
      research_instructions: "",
      research_depth: "standard",
    });
  });

  it("keeps entered details visible and shows a retryable message when report creation fails", async () => {
    const user = userEvent.setup();
    const failure = { detail: "Research request could not be saved. Try again." };
    fetch.mockImplementation(async (url, options) => {
      const opts = options || {};
      if (url === "/api/research-reports/stats") return jsonResponse(EMPTY_COUNTS, 200);
      if (isCreate(url, opts)) return jsonResponse(failure, 503);
      throw unexpected(url);
    });

    renderPage();
    expect(await screen.findByRole("heading", { name: "Prospect Profile" })).toBeInTheDocument();
    await user.type(screen.getByTestId("company-name"), "Northstar Systems");
    await user.click(screen.getByTestId("start-research"));

    expect(await screen.findByRole("alert")).toHaveTextContent("Research request could not be saved. Try again.");
    expect(screen.getByTestId("company-name")).toHaveValue("Northstar Systems");
    expect(screen.getByTestId("start-research")).toBeEnabled();
  });
});
