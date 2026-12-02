import type { Film, FilmEvent } from "../api/client";
import { Card, usd } from "../components/ui";
import StoryStop from "./StoryStop";
import { CostStop, FilmScreen, MoodboardStop, ShotsNeedYou, StoryboardStop } from "./LookStops";

const STOPS: Record<string, (p: { film: Film; onDone: () => void }) => React.ReactElement | null> = {
  story: StoryStop,
  moodboard: MoodboardStop,
  storyboard: StoryboardStop,
  cost: CostStop,
};

export function registerStop(name: string, c: (p: { film: Film; onDone: () => void }) => React.ReactElement | null) {
  STOPS[name] = c;
}

function activity(event: FilmEvent): { text: string; tone: string } | null {
  if (event.type === "step" && ["running", "checking", "locked"].includes(String(event.status))) {
    const action = event.status === "locked" ? "Done" : event.status === "checking" ? "Checking" : "Working";
    return { text: String(event.plain || event.name), tone: action };
  }
  if (event.type === "repair") return { text: `Repairing ${event.target} · ${event.repair}`, tone: "Repair" };
  if (event.type === "shot") return { text: `Shot ${event.beat}`, tone: event.status === "locked" ? "Done" : "Working" };
  return null;
}

export default function BrandView({ film, events, refresh }: { film: Film; events: FilmEvent[]; refresh: () => void }) {
  const steps = Object.values(film.state.steps);
  const done = steps.filter((s) => s.status === "locked" || s.status === "skipped").length;
  const cur = film.current;
  const Stop = cur?.stop ? STOPS[cur.stop] : null;
  const st = cur ? film.state.steps[String(cur.step)] : null;
  const working = !!cur && ["waiting", "running", "checking", "stale"].includes(cur.status);
  const active = [...events].reverse().find((event) => event.type === "step" && event.step === cur?.step && event.plain);
  const recent = events.map(activity).filter((row) => row !== null).slice(-5).reverse();
  const title = !cur ? "Export complete" : cur.status === "needs_approval" ? "Approval needed" :
    working ? String(active?.plain || "Preparing your film") : "Action needed";
  return (
    <div className="space-y-4">
      <Card className="run-overview">
        <div className="run-heading">
          <div className="run-status">
            <span className="run-indicator" data-running={working} aria-hidden="true" />
            <div>
              <p className="run-label">{working ? "Processing" : cur?.status === "needs_approval" ? "Paused for review" : cur ? "Paused" : "Complete"}</p>
              <h2 aria-live="polite">{title}</h2>
            </div>
          </div>
          <div className="run-metrics">
            <span>{done} of {steps.length} steps</span>
            <span>Spent {usd(film.state.cost?.used)}</span>
          </div>
        </div>
        <div className="run-progress" role="progressbar" aria-label="Film progress" aria-valuemin={0} aria-valuemax={steps.length || 1} aria-valuenow={done}>
          <span style={{ width: `${steps.length ? (100 * done) / steps.length : 0}%` }} />
          {working && <i aria-hidden="true" />}
        </div>
        {cur?.status === "needs_user" && cur.step !== 27 && st?.note && <p role="alert" className="mt-3 text-sm text-red-700">{st.note}</p>}
      </Card>
      {recent.length > 0 && (
        <section className="run-activity" aria-label="Production activity">
          <h2>Production activity</h2>
          <ul>
            {recent.map((row, index) => <li key={`${row.tone}-${row.text}-${index}`}><span data-tone={row.tone}>{row.tone}</span><span>{row.text}</span></li>)}
          </ul>
        </section>
      )}
      {Stop && <Card><Stop film={film} onDone={refresh} /></Card>}
      {cur?.status === "needs_user" && cur.step === 27 && <Card><ShotsNeedYou film={film} onDone={refresh} /></Card>}
      {!cur && <Card><FilmScreen film={film} onDone={refresh} /></Card>}
    </div>
  );
}
