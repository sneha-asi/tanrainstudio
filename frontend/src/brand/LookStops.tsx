import { browserReplay } from "../api/mode";
import { useEffect, useState } from "react";
import { api, fileUrl, type Film } from "../api/client";
import { usd } from "../components/ui";
import ApproveBar from "./ApproveBar";
import ChangeDialog from "./ChangeDialog";

type Issue = { because: string; note: string; repair: string };
type Mood = { looks: { title: string; text: string }[]; boards: string[]; style_prefix: string | null; issue: Issue | null; suggested_prefix: string | null };

export function MoodboardStop({ film, onDone }: { film: Film; onDone: () => void }) {
  const [m, setM] = useState<Mood | null>(null);
  const [choice, setChoice] = useState<string>("fix");
  useEffect(() => { api.stop<Mood>(film.id, "moodboard").then(setM); }, [film.id]);
  if (!m) return null;
  return (
    <div>
      <h2 className="text-xl font-medium">The look</h2>
      <div className="mt-3 grid gap-3 md:grid-cols-2">
        {(m.looks ?? []).slice(0, 2).map((l) => (
          <div key={l.title} className="rounded-lg border border-ink/10 bg-white p-3 text-sm"><h3 className="font-medium">{l.title}</h3><p className="mt-1 text-ink/70">{l.text}</p></div>
        ))}
      </div>
      <div className="mt-3 flex gap-2 overflow-x-auto">{(m.boards ?? []).map((b) => <img key={b} src={fileUrl(film.id, b)} alt={b} className="h-32 rounded" />)}</div>
      <h3 className="mt-4 text-sm font-medium">The look in words (used at the start of every shot)</h3>
      <p className="mt-1 rounded bg-white p-3 text-sm">{m.style_prefix}</p>
      {m.issue && (
        <div role="alert" className="mt-3 rounded-lg border border-accent/50 bg-accent/10 p-3 text-sm">
          <p><b>One thing to decide:</b> this description {m.issue.note.replace(/^names/, "mentions")}.</p>
          <p className="mt-2">Suggested: <i>{m.suggested_prefix}</i></p>
          <label className="mt-2 mr-4 inline-flex gap-1"><input type="radio" checked={choice === "fix"} onChange={() => setChoice("fix")} /> Use the suggestion</label>
          <label className="mt-2 inline-flex gap-1"><input type="radio" checked={choice === "as written"} onChange={() => setChoice("as written")} /> Keep it as written</label>
        </div>
      )}
      <ApproveBar approveLabel="Approve the look" onApprove={() => api.approve(film.id, "moodboard", { choice: m.issue ? choice : undefined }).then(onDone)} onChanges={(c) => api.changes(film.id, "moodboard", c).then(onDone)} />
    </div>
  );
}

type Board = { frames: { beat: string; start: string; end: string; notes: string; image: string }[] };
export function StoryboardStop({ film, onDone }: { film: Film; onDone: () => void }) {
  const [b, setB] = useState<Board | null>(null);
  useEffect(() => { api.stop<Board>(film.id, "storyboard").then(setB); }, [film.id]);
  if (!b) return null;
  return (
    <div>
      <h2 className="text-xl font-medium">Storyboard</h2>
      <div className="mt-3 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
        {(b.frames ?? []).map((f) => (
          <figure key={f.beat} className="rounded-lg border border-ink/10 bg-white p-2 text-sm">
            <img src={fileUrl(film.id, f.image)} alt={`shot ${f.beat}`} className="w-full rounded" />
            <figcaption className="mt-1"><span className="tabular-nums text-ink/50">{f.start}–{f.end}s</span> {f.notes}</figcaption>
          </figure>
        ))}
      </div>
      <ApproveBar approveLabel="Approve the storyboard" onApprove={() => api.approve(film.id, "storyboard").then(onDone)} onChanges={(c) => api.changes(film.id, "storyboard", c).then(onDone)} />
    </div>
  );
}

type CostView = { estimate: { shots: { beat: string; seconds: number; price: number }[]; estimate: number; maximum: number; quality: string; bill_estimate: number }; cost: { range?: [number, number] }; disclaimer: { text: string; placement: string } | null; things_to_avoid: string[]; cap: number | null; over_cap: boolean; plates_locked: boolean };
export function CostStop({ film, onDone }: { film: Film; onDone: () => void }) {
  const [c, setC] = useState<CostView | null>(null);
  useEffect(() => { api.stop<CostView>(film.id, "cost").then(setC); }, [film.id]);
  if (!c?.estimate) return null;
  const e = c.estimate;
  return (
    <div>
      <h2 className="text-xl font-medium">Ready to film</h2>
      <div className="mt-3 grid gap-3 sm:grid-cols-3" data-testid="cost">
        <div className="rounded-lg bg-white p-3"><p className="text-xs text-ink/60">First guess</p><p className="text-lg">{c.cost.range ? `${usd(c.cost.range[0])}–${usd(c.cost.range[1])}` : "—"}</p></div>
        <div className="rounded-lg bg-white p-3"><p className="text-xs text-ink/60">Estimate ({e.shots.length} shots, {e.quality})</p><p className="text-lg font-medium">{usd(e.estimate)}</p></div>
        <div className="rounded-lg bg-white p-3"><p className="text-xs text-ink/60">Most it can cost (every retry)</p><p className="text-lg">{usd(e.maximum)}</p></div>
      </div>
      <p className="mt-2 text-xs text-ink/60">{browserReplay ? "Reference estimate from the recorded demo. No credits are spent." : `Credits used + 10% (about ${usd(e.bill_estimate)}).`}{c.cap ? ` Your cap: ${usd(c.cap)}.` : ""}</p>
      {c.over_cap && <p role="alert" className="mt-2 text-sm text-red-700">The estimate is over your budget cap.</p>}
      <ul className="mt-3 text-sm"><li>Disclaimer: {c.disclaimer ? `${c.disclaimer.text} (${c.disclaimer.placement})` : "none"}</li><li>Things to avoid: {c.things_to_avoid.join(", ") || "none"}</li></ul>
      <ApproveBar approveLabel="Approve and start filming" disabled={!c.plates_locked} onApprove={() => api.approve(film.id, "cost").then(onDone)} onChanges={(x) => api.changes(film.id, "cost", x).then(onDone)} />
    </div>
  );
}

export function FilmScreen({ film, onDone }: { film: Film; onDone: () => void }) {
  const [d, setD] = useState<{ name: string; path: string; label: string }[]>([]);
  useEffect(() => { api.downloads(film.id).then(setD); }, [film.id]);
  return (
    <div>
      <h2 className="text-xl font-medium">Your film</h2>
      <div className="mt-3 grid gap-4 md:grid-cols-[2fr_1fr]">
        {d.map((x) => (
          <figure key={x.path}>
            <video controls src={fileUrl(film.id, x.path)} className="w-full rounded bg-black" />
            <figcaption className="mt-1 text-sm"><a className="underline" href={fileUrl(film.id, x.path)} download>Download {x.label}</a></figcaption>
          </figure>
        ))}
      </div>
      {film.state.run_mode === "replay" && film.files.includes("audio/final/music_1.mp3") && (
        <p className="mt-3 text-sm text-ink/60">Ambience and music by ElevenLabs.</p>
      )}
      {!browserReplay && <ChangeDialog film={film} onDone={onDone} />}
    </div>
  );
}

export function ShotsNeedYou({ film, onDone }: { film: Film; onDone: () => void }) {
  const shots = (film.state.steps["27"] as { shots?: Record<string, { status: string; reason?: string }> }).shots ?? {};
  const stuck = Object.entries(shots).filter(([, s]) => s.status === "needs_user");
  if (!stuck.length) return null;
  return (
    <div>
      <h2 className="text-lg font-medium">A shot needs your call</h2>
      {stuck.map(([beat, s]) => (
        <div key={beat} className="mt-3 rounded-lg border border-ink/10 bg-white p-3 text-sm">
          <p>Shot {beat}: {s.reason}</p>
          <button className="mt-2 rounded-lg border border-ink/20 px-3 py-1.5" onClick={() => api.leaveOut(film.id, beat).then(onDone)}>
            Leave it out (its time goes to the end card)
          </button>
        </div>
      ))}
    </div>
  );
}
