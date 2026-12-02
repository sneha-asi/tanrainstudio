import { useEffect, useState } from "react";
import { api, type Film, type FilmEvent, type StepInfo } from "../api/client";
import { Card, StatusDot, statusLabel } from "../components/ui";

function eventLine(e: FilmEvent): string | null {
  if (e.type === "step") return `${e.step} ${e.name}: ${statusLabel[e.status as string] ?? e.status}${e.note ? ` (${e.note})` : ""}`;
  if (e.type === "verdict") return `${e.check_id} ${e.pass === false ? "FAIL" : e.pass === null ? "—" : "pass"} · ${e.target}${e.note ? ` · ${e.note}` : ""}`;
  if (e.type === "repair") return `shot-doctor → ${e.repair} (${e.target}, attempt ${e.attempt}, because ${e.because})`;
  if (e.type === "stop") return `stop: ${e.stop} — waiting for the brand`;
  if (e.type === "film_done") return "film finished";
  if (e.type === "cost") return `cost: ${e.note}`;
  if (e.type === "cut") return `cut: ${e.note}`;
  return null;
}

export default function StudioView({ film, events }: { film: Film; events: FilmEvent[] }) {
  const [steps, setSteps] = useState<StepInfo[]>([]);
  useEffect(() => {
    api.steps().then(setSteps).catch(() => setSteps([]));
  }, []);
  const lines = events.map((e) => [e, eventLine(e)] as const).filter(([, l]) => l).slice(-500).reverse();
  return (
    <div className="grid gap-4 md:grid-cols-[1fr_1.2fr]">
      <Card>
        <h2 className="font-medium">Steps</h2>
        <ol className="mt-3 space-y-1.5 text-sm" data-testid="step-list">
          {steps.map((s) => {
            const st = film.state.steps[String(s.id)] ?? { status: "waiting" };
            return (
              <li key={s.id} className="flex items-start gap-2">
                <StatusDot status={st.status} />
                <span className="w-6 text-ink/40 tabular-nums">{s.id}</span>
                <span className="flex-1">
                  {s.name}
                  {st.note && <span className="block text-xs text-ink/50">{st.note}</span>}
                </span>
                <span className="text-xs text-ink/50" data-testid={`step-${s.id}`}>{statusLabel[st.status] ?? st.status}</span>
              </li>
            );
          })}
        </ol>
      </Card>
      <Card>
        <h2 className="font-medium">Live check log</h2>
        <ul className="mt-3 max-h-[70vh] space-y-1 overflow-auto font-mono text-xs" data-testid="check-log">
          {lines.map(([e, l], i) => (
            <li key={i} className={e.type === "verdict" && e.pass === false ? "text-red-700" : e.type === "repair" ? "text-accent" : ""}>
              {l}
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
