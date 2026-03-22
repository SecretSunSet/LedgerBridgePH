import { BootstrapStatusPanel } from "../components/bootstrap-status-panel";
import { getApiBootstrapStatus } from "../lib/api-status";

export const dynamic = "force-dynamic";

export default async function HomePage() {
  const status = await getApiBootstrapStatus();

  return (
    <main className="mx-auto flex min-h-screen w-full max-w-7xl flex-col px-6 py-10 sm:px-10 lg:px-12">
      <div className="mb-10 flex flex-col gap-6 lg:flex-row lg:items-end lg:justify-between">
        <div className="max-w-3xl space-y-4">
          <p className="font-[family-name:var(--font-mono)] text-xs uppercase tracking-[0.35em] text-[color:var(--color-ink-soft)]">
            LedgerBridge PH
          </p>
          <h1 className="max-w-4xl text-5xl font-semibold tracking-tight text-white sm:text-6xl">
            Monorepo bootstrap for reconciliation-safe development.
          </h1>
          <p className="max-w-2xl text-base leading-8 text-[color:var(--color-ink-soft)] sm:text-lg">
            This first slice stands up the web and API surfaces, shared
            contracts, and local infrastructure so the later tenant,
            import-pipeline, and audit-heavy modules build on one runtime shape.
          </p>
        </div>

        <div className="rounded-full border border-white/10 bg-white/5 px-4 py-2 font-[family-name:var(--font-mono)] text-xs uppercase tracking-[0.3em] text-[color:var(--color-ink-soft)]">
          Task Pack 00
        </div>
      </div>

      <BootstrapStatusPanel status={status} />
    </main>
  );
}
