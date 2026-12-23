import { describe, expect, it } from "vitest";
import { render, screen } from "@testing-library/react";
import AlertCard from "./AlertCard.jsx";

describe("AlertCard", () => {
  it("renders its title and guidance in the requested tone", async () => {
    render(
      <AlertCard tone="warning" title="Check the supplied details">
        Confirm uncertain information before relying on it.
      </AlertCard>,
    );

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveClass("ds-alert", "tone-warning");
    expect(alert).toHaveTextContent("Check the supplied details");
    expect(alert).toHaveTextContent("Confirm uncertain information before relying on it.");
  });

  it("renders a message when children are not provided", async () => {
    render(<AlertCard tone="info" message="No verified sources are available." />);

    expect(await screen.findByRole("alert")).toHaveTextContent("No verified sources are available.");
  });
});
