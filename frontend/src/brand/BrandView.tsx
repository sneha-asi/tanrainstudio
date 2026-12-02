import type { Film } from "../api/client";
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

export default function BrandView({ film, refresh }: { film: Film; refresh: () => void }) {
  const steps = Object.values(film.state.steps);
  const done = steps.filter((s) => s.status === "locked" || s.status === "skipped").length;
  const cur = film.current;
  const Stop = cur?.stop ? STOPS[cur.stop] : null;
  const st = cur ? film.state.steps[String(cur.step)] : null;
  return (
    <div className="space-y-4">
      <Card>
        <div className="flex flex-wrap justify-between gap-2 text-sm">
          <span>{cur ? (cur.status === "needs_approval" ? "Waiting for you" : cur.status === "needs_user" ? "We need you" : "Working…") : "Your film is ready"}</span>
          <span className="text-ink/60">Spent {usd(film.state.cost?.used)}{film.state.cost?.estimate ? ` of ${usd(film.state.cost.estimate)} estimate` : ""}</span>
        </div>
        <div className="mt-2 h-2 rounded bg-ink/10">
          <div className="h-2 rounded bg-accent transition-all" style={{ width: `${(100 * done) / steps.length}%` }} />
        </div>
        {cur?.status === "needs_user" && st?.note && <p role="alert" className="mt-3 text-sm text-red-700">{st.note}</p>}
      </Card>
      {Stop && <Card><Stop film={film} onDone={refresh} /></Card>}
      {cur?.status === "needs_user" && cur.step === 27 && <Card><ShotsNeedYou film={film} onDone={refresh} /></Card>}
      {!cur && <Card><FilmScreen film={film} onDone={refresh} /></Card>}
    </div>
  );
}
