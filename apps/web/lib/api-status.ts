import type {
  BootstrapApiStatus,
  ReadyzResponse,
} from "@ledgerbridge/shared-types";

const DEFAULT_API_BASE_URL = "http://localhost:8000";

function normalizeApiBaseUrl(value?: string) {
  return (value ?? DEFAULT_API_BASE_URL).replace(/\/+$/, "");
}

export async function getApiBootstrapStatus(
  fetcher: typeof fetch = fetch,
): Promise<BootstrapApiStatus> {
  const apiBaseUrl = normalizeApiBaseUrl(process.env.NEXT_PUBLIC_API_BASE_URL);
  const readyUrl = `${apiBaseUrl}/readyz`;

  try {
    const response = await fetcher(readyUrl, {
      cache: "no-store",
      headers: {
        Accept: "application/json",
      },
    });

    const payload = (await response.json()) as Partial<ReadyzResponse>;
    const reachable = response.ok || response.status === 503;
    const overallStatus = reachable
      ? payload.status === "degraded"
        ? "degraded"
        : "ok"
      : "unreachable";

    return {
      apiBaseUrl,
      reachable,
      overallStatus,
      summary:
        overallStatus === "ok"
          ? "API reachable and dependencies ready."
          : overallStatus === "degraded"
            ? "API reachable, but at least one dependency is degraded."
            : "API unreachable from the bootstrap web app.",
      statusCode: response.status,
      checks: payload.checks ?? {},
      lastCheckedAt: new Date().toISOString(),
    };
  } catch {
    return {
      apiBaseUrl,
      reachable: false,
      overallStatus: "unreachable",
      summary: "API unreachable from the bootstrap web app.",
      statusCode: null,
      checks: {},
      lastCheckedAt: new Date().toISOString(),
    };
  }
}
