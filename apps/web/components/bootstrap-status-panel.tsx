import type { BootstrapApiStatus } from "@ledgerbridge/shared-types";
import { PanelCard, StatusBadge } from "@ledgerbridge/ui";

type BootstrapStatusPanelProps = {
  status: BootstrapApiStatus;
};

function getTone(
  overallStatus: BootstrapApiStatus["overallStatus"],
): "success" | "warning" | "danger" {
  if (overallStatus === "ok") {
    return "success";
  }

  if (overallStatus === "degraded") {
    return "warning";
  }

  return "danger";
}

export function BootstrapStatusPanel({
  status,
}: BootstrapStatusPanelProps) {
  const tone = getTone(status.overallStatus);
  const checks = Object.entries(status.checks);

  return (
    <section className="grid gap-6 lg:grid-cols-[1.45fr_0.95fr]">
      <PanelCard className="relative overflow-hidden border-sky-200/10 bg-slate-950/55">
        <div className="absolute inset-x-0 top-0 h-px bg-gradient-to-r from-transparent via-sky-300/70 to-transparent" />
        <div className="flex flex-col gap-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div className="space-y-2">
              <p className="font-[family-name:var(--font-mono)] text-xs uppercase tracking-[0.32em] text-[color:var(--color-ink-soft)]">
                Local Bootstrap Status
              </p>
              <h2 className="text-3xl font-semibold tracking-tight text-white">
                Repository foundation online
              </h2>
            </div>
            <StatusBadge tone={tone}>
              {status.overallStatus === "ok"
                ? "Ready"
                : status.overallStatus === "degraded"
                  ? "Dependency Warning"
                  : "Unreachable"}
            </StatusBadge>
          </div>

          <p className="max-w-2xl text-sm leading-7 text-[color:var(--color-ink-soft)]">
            {status.summary} The web bootstrap surface reads the configured API
            base URL and checks the readiness contract so the local developer
            environment exposes blocked states immediately.
          </p>

          <dl className="grid gap-4 md:grid-cols-3">
            <div className="rounded-2xl border border-white/10 bg-white/5 p-4">
              <dt className="font-[family-name:var(--font-mono)] text-[11px] uppercase tracking-[0.26em] text-[color:var(--color-ink-soft)]">
                API Base URL
              </dt>
              <dd className="mt-2 break-all text-sm font-medium text-white">
                {status.apiBaseUrl}
              </dd>
            </div>
            <div className="rounded-2xl border border-white/10 bg-white/5 p-4">
              <dt className="font-[family-name:var(--font-mono)] text-[11px] uppercase tracking-[0.26em] text-[color:var(--color-ink-soft)]">
                Ready Status Code
              </dt>
              <dd className="mt-2 text-sm font-medium text-white">
                {status.statusCode ?? "No response"}
              </dd>
            </div>
            <div className="rounded-2xl border border-white/10 bg-white/5 p-4">
              <dt className="font-[family-name:var(--font-mono)] text-[11px] uppercase tracking-[0.26em] text-[color:var(--color-ink-soft)]">
                Last Checked
              </dt>
              <dd className="mt-2 text-sm font-medium text-white">
                {new Date(status.lastCheckedAt).toLocaleString("en-PH", {
                  hour12: false,
                  timeZone: "Asia/Manila",
                })}
              </dd>
            </div>
          </dl>
        </div>
      </PanelCard>

      <PanelCard className="border-white/10 bg-slate-950/45">
        <div className="space-y-5">
          <div className="space-y-2">
            <p className="font-[family-name:var(--font-mono)] text-xs uppercase tracking-[0.32em] text-[color:var(--color-ink-soft)]">
              Dependency Checks
            </p>
            <h3 className="text-xl font-semibold text-white">
              API readiness breakdown
            </h3>
          </div>

          {checks.length > 0 ? (
            <ul className="space-y-3">
              {checks.map(([name, check]) => (
                <li
                  key={name}
                  className="flex items-center justify-between rounded-2xl border border-white/10 bg-white/5 px-4 py-3"
                >
                  <span className="text-sm font-medium capitalize text-white">
                    {name.replace(/_/g, " ")}
                  </span>
                  <StatusBadge tone={check.status === "ok" ? "success" : "danger"}>
                    {check.status}
                  </StatusBadge>
                </li>
              ))}
            </ul>
          ) : (
            <div className="rounded-2xl border border-dashed border-white/10 bg-white/[0.03] p-4 text-sm leading-7 text-[color:var(--color-ink-soft)]">
              Dependency details appear here once the API responds with a
              readiness payload. If the panel stays empty, start the API on port
              8000 and confirm `GET /readyz` is reachable.
            </div>
          )}

          <div className="rounded-2xl border border-sky-300/10 bg-sky-400/5 p-4 text-sm leading-7 text-[color:var(--color-ink-soft)]">
            Expected local ports: web `3000`, API `8000`, PostgreSQL `55432`,
            Redis `6379`, MinIO API `9000`, MinIO Console `9001`.
          </div>
        </div>
      </PanelCard>
    </section>
  );
}
