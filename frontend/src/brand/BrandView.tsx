import type { Film } from "../api/client";
import { Card } from "../components/ui";

export default function BrandView({ film }: { film: Film }) {
  const done = Object.values(film.state.steps).filter((s) => s.status === "locked" || s.status === "skipped").length;
  const total = Object.keys(film.state.steps).length;
  return (
    <Card>
      <p className="text-sm text-ink/70">Your film is {Math.round((100 * done) / total)}% of the way there.</p>
      <div className="mt-2 h-2 rounded bg-ink/10">
        <div className="h-2 rounded bg-accent" style={{ width: `${(100 * done) / total}%` }} />
      </div>
    </Card>
  );
}
