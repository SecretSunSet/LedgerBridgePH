import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { BootstrapStatusPanel } from "../components/bootstrap-status-panel";

describe("BootstrapStatusPanel", () => {
  it("renders a ready state with dependency statuses", () => {
    render(
      <BootstrapStatusPanel
        status={{
          apiBaseUrl: "http://localhost:8000",
          reachable: true,
          overallStatus: "ok",
          summary: "API reachable and dependencies ready.",
          statusCode: 200,
          checks: {
            postgres: { status: "ok" },
            redis: { status: "ok" },
          },
          lastCheckedAt: "2026-03-22T04:00:00.000Z",
        }}
      />,
    );

    expect(screen.getByText("Repository foundation online")).toBeInTheDocument();
    expect(screen.getByText("Ready")).toBeInTheDocument();
    expect(screen.getByText("postgres")).toBeInTheDocument();
    expect(screen.getAllByText("ok")).toHaveLength(2);
  });

  it("renders an unreachable state without dependency details", () => {
    render(
      <BootstrapStatusPanel
        status={{
          apiBaseUrl: "http://localhost:8000",
          reachable: false,
          overallStatus: "unreachable",
          summary: "API unreachable from the bootstrap web app.",
          statusCode: null,
          checks: {},
          lastCheckedAt: "2026-03-22T04:00:00.000Z",
        }}
      />,
    );

    expect(screen.getByText("Unreachable")).toBeInTheDocument();
    expect(
      screen.getByText(/Dependency details appear here once the API responds/i),
    ).toBeInTheDocument();
  });
});
