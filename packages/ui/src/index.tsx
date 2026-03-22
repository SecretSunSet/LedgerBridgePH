import type { HTMLAttributes, PropsWithChildren } from "react";

type Tone = "neutral" | "success" | "warning" | "danger";

const badgeToneClassNames: Record<Tone, string> = {
  neutral:
    "border-white/10 bg-white/5 text-[color:var(--color-ink-soft)]",
  success:
    "border-emerald-400/30 bg-emerald-500/10 text-emerald-200",
  warning:
    "border-amber-400/30 bg-amber-500/10 text-amber-200",
  danger: "border-rose-400/30 bg-rose-500/10 text-rose-200",
};

export function cx(...classNames: Array<string | false | null | undefined>) {
  return classNames.filter(Boolean).join(" ");
}

export function PanelCard({
  className,
  ...props
}: HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cx(
        "rounded-3xl border border-white/10 bg-white/5 p-6 shadow-[0_24px_80px_rgba(8,15,33,0.3)] backdrop-blur",
        className,
      )}
      {...props}
    />
  );
}

export function StatusBadge({
  children,
  tone = "neutral",
}: PropsWithChildren<{ tone?: Tone }>) {
  return (
    <span
      className={cx(
        "inline-flex items-center rounded-full border px-3 py-1 text-[11px] font-semibold uppercase tracking-[0.24em]",
        badgeToneClassNames[tone],
      )}
    >
      {children}
    </span>
  );
}
