import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen, within } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import App from "./App.jsx";

describe("App", () => {
  beforeEach(async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async (url) => {
        if (String(url).endsWith("/research-reports/stats")) {
          return {
            ok: true,
            status: 200,
            headers: { get: () => "application/json" },
            json: async () => ({ drafts: 2, in_progress: 1, complete: 3, needs_attention: 0 }),
          };
        }
        throw new Error(`Unexpected request: ${url}`);
      }),
    );
  });

  afterEach(async () => {
    vi.unstubAllGlobals();
  });

  it("shows the Prospect Profile and report counts returned by the API", async () => {
    render(
      <MemoryRouter initialEntries={["/"]} future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <App />
      </MemoryRouter>,
    );

    expect(await screen.findByRole("heading", { name: "Page not found" })).toBeInTheDocument();
    const counts = await screen.findByTestId("prospect-report-counts");
    expect(within(counts).getByText("Drafts")).toBeInTheDocument();
    expect(await within(counts).findByText("2")).toBeInTheDocument();
    expect(fetch).toHaveBeenCalledWith(
      "/api/research-reports/stats",
      expect.objectContaining({ headers: {} }),
    );
  });
});
