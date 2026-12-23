import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import ResearchReportsPage from "./ResearchReportsPage.jsx";

const routerFuture = { v7_startTransition: true, v7_relativeSplatPath: true };
const EMPTY_HEADERS = { headers: {} };

function jsonResponse(body, status = 200) {
  return {
    ok: status >= 200 && status < 300,
    status,
    headers: { get: () => "application/json" },
    json: async () => body,
  };
}

const unexpectedRequest = (url) => new Error("Unexpected request: " + url);

const report = {
  id: 31,
  company_name: "Northstar Systems",
  status: "complete",
  review_status: "none",
  operating_regions: "UAE",
  last_updated_at: "2025-01-11T09:00:00Z",
};

function renderReportsPage() {
  return render(
    <MemoryRouter initialEntries={["/reports"]} future={routerFuture}>
      <Routes>
        <Route path="/reports" element={<ResearchReportsPage />} />
        <Route path="/reports/:reportId" element={<h1>Research report opened</h1>} />
        <Route path="/" element={<h1>Prospect Profile opened</h1>} />
      </Routes>
    </MemoryRouter>,
  );
}

describe("ResearchReportsPage", () => {
  beforeEach(async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async (url) => {
        if (url === "/api/research-reports" || url.startsWith("/api/research-reports?")) {
          return jsonResponse({ items: [report], total: 1 });
        }
        if (url === "/api/research-reports/stats") {
          return jsonResponse({ drafts: 2, in_progress: 1, complete: 3, needs_attention: 1 });
        }
        throw unexpectedRequest(url);
      }),
    );
  });

  afterEach(async () => {
    vi.unstubAllGlobals();
  });

  it("renders the fetched report, counts, and opens its detail page", async () => {
    const user = userEvent.setup();
    renderReportsPage();

    expect(await screen.findByRole("heading", { name: "Research reports" })).toBeInTheDocument();
    const row = await screen.findByTestId("report-row");
    expect(within(row).getByText("Northstar Systems")).toBeInTheDocument();
    expect(within(row).getByText("Complete")).toBeInTheDocument();
    expect(screen.getByTestId("report-stats")).toHaveTextContent("3");
    expect(fetch).toHaveBeenCalledWith("/api/research-reports", expect.objectContaining(EMPTY_HEADERS));

    await user.click(within(row).getByRole("button", { name: "Open report" }));
    expect(await screen.findByRole("heading", { name: "Research report opened" })).toBeInTheDocument();
  });

  it("shows a loading state while the reports request is pending", async () => {
    let resolveReports;
    fetch.mockImplementation((url) => {
      if (url === "/api/research-reports") {
        return new Promise((resolve) => {
          resolveReports = resolve;
        });
      }
      if (url === "/api/research-reports/stats") {
        return Promise.resolve(jsonResponse({ drafts: 0, in_progress: 0, complete: 0, needs_attention: 0 }));
      }
      throw unexpectedRequest(url);
    });

    renderReportsPage();
    expect(await screen.findByRole("status")).toHaveTextContent("Loading reports");

    resolveReports(jsonResponse({ items: [], total: 0 }));
    expect(await screen.findByText("No reports yet. Create a prospect analysis to get started.")).toBeInTheDocument();
  });

  it("shows the empty state and lets the user start a new analysis", async () => {
    const user = userEvent.setup();
    fetch.mockImplementation(async (url) => {
      if (url === "/api/research-reports") return jsonResponse({ items: [], total: 0 });
      if (url === "/api/research-reports/stats") {
        return jsonResponse({ drafts: 0, in_progress: 0, complete: 0, needs_attention: 0 });
      }
      throw unexpectedRequest(url);
    });

    renderReportsPage();
    expect(await screen.findByText("No reports yet. Create a prospect analysis to get started.")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "New prospect analysis" }));
    expect(await screen.findByRole("heading", { name: "Prospect Profile opened" })).toBeInTheDocument();
  });

  it("shows the server error and recovers when the user retries", async () => {
    const user = userEvent.setup();
    fetch
      .mockImplementationOnce(async () => jsonResponse({ detail: "Report service is unavailable." }, 503))
      .mockImplementation(async (url) => {
        if (url === "/api/research-reports") return jsonResponse({ items: [report], total: 1 });
        if (url === "/api/research-reports/stats") {
          return jsonResponse({ drafts: 0, in_progress: 0, complete: 1, needs_attention: 0 });
        }
        throw unexpectedRequest(url);
      });

    renderReportsPage();
    expect(await screen.findByRole("alert")).toHaveTextContent("Report service is unavailable.");
    await user.click(screen.getByRole("button", { name: "Retry" }));

    expect(await screen.findByTestId("report-row")).toHaveTextContent("Northstar Systems");
  });
});
