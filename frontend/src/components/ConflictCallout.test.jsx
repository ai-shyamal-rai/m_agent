import { describe, expect, it, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import ConflictCallout from "./ConflictCallout.jsx";

describe("ConflictCallout", () => {
  it("shows detected conflicts and lets the user open prospect correction", async () => {
    const user = userEvent.setup();
    const onCorrect = vi.fn();
    render(
      <ConflictCallout
        conflicts={[{ field: "company_website", message: "The website may not match the company name." }]}
        onCorrect={onCorrect}
      />,
    );

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("Conflicting information needs review");
    expect(alert).toHaveTextContent("company_website:");
    expect(alert).toHaveTextContent("The website may not match the company name.");

    await user.click(screen.getByRole("button", { name: "Correct prospect details" }));
    expect(onCorrect).toHaveBeenCalledTimes(1);
  });

  it("renders nothing when there are no conflicts", async () => {
    const { container } = render(<ConflictCallout conflicts={[]} />);
    expect(container.firstChild).toBeNull();
  });
});
