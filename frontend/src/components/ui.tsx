import type { ReactNode } from "react";

const dot: Record<string, string> = {
  locked: "bg-green-600",
  skipped: "bg-ink/20",
  running: "bg-accent animate-pulse",
  checking: "bg-blue-500 animate-pulse",
  needs_approval: "bg-accent",
  needs_user: "bg-red-600",
  failed: "bg-red-600",
  stale: "bg-yellow-500",
  waiting: "bg-ink/10 border border-ink/20",
};

export const statusLabel: Record<string, string> = {
  locked: "done",
  skipped: "skipped",
  running: "working",
  checking: "checking",
  needs_approval: "waiting for you",
  needs_user: "needs you",
  failed: "failed",
  stale: "out of date",
  waiting: "waiting",
};

export function StatusDot({ status }: { status: string }) {
  return <span aria-label={status} className={`inline-block h-2.5 w-2.5 shrink-0 rounded-full ${dot[status] ?? "bg-ink/10"}`} />;
}

export function Card({ children, className = "" }: { children: ReactNode; className?: string }) {
  return <section className={`rounded-xl border border-ink/10 bg-white p-5 ${className}`}>{children}</section>;
}

export function Button({ children, onClick, kind = "primary", disabled, type = "button" }: { children: ReactNode; onClick?: () => void; kind?: "primary" | "ghost"; disabled?: boolean; type?: "button" | "submit" }) {
  const cls = kind === "primary" ? "bg-ink text-paper hover:bg-ink/85" : "border border-ink/20 hover:bg-ink/5";
  return (
    <button type={type} disabled={disabled} onClick={onClick} className={`rounded-lg px-4 py-2 text-sm font-medium disabled:opacity-40 ${cls}`}>
      {children}
    </button>
  );
}

export const usd = (n?: number | null) => (n == null ? "—" : `$${n.toFixed(2)}`);
