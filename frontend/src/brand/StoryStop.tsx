import { useEffect, useState } from "react";
import { api, fileUrl, type Film } from "../api/client";
import ApproveBar from "./ApproveBar";

type Concept = { title: string; premise: string; story: string; hook: string };
type Story = { phase: "concept" | "script"; options: Concept[]; questions: string[]; picked: string | null; script: string | null; scenes: Record<string, string>[] };

export default function StoryStop({ film, onDone }: { film: Film; onDone: () => void }) {
  const [s, setS] = useState<Story | null>(null);
  const [pick, setPick] = useState<string | null>(null);
  const [own, setOwn] = useState("");
  const [error, setError] = useState<string | null>(null);
  useEffect(() => {
    api.stop<Story>(film.id, "story").then((d) => setS({ ...d, options: d.options ?? [], questions: d.questions ?? [], scenes: d.scenes ?? [] }));
  }, [film.id, film.current?.step]);
  if (!s) return null;
  const act = (p: Promise<unknown>) => p.then(onDone).catch((e) => setError(String(e.message ?? e)));

  if (s.phase === "concept") {
    return (
      <div>
        <h2 className="text-xl font-medium">Pick your story</h2>
        {s.options.length > 0 ? (
          <div className="mt-4 grid gap-3 md:grid-cols-3">
            {s.options.map((c) => (
              <button key={c.title} onClick={() => setPick(c.title)} data-testid="concept"
                className={`rounded-xl border p-4 text-left ${pick === c.title ? "border-accent ring-2 ring-accent/40" : "border-ink/10 bg-white"}`}>
                <h3 className="font-medium">{c.title}</h3>
                <p className="mt-1 text-sm italic text-ink/70">{c.premise}</p>
                <p className="mt-2 line-clamp-6 text-sm">{c.story}</p>
              </button>
            ))}
          </div>
        ) : (
          <div className="mt-4">
            <p className="text-sm text-ink/70">You're writing this one. A few questions to help:</p>
            <ul className="mt-2 list-disc pl-6 text-sm">{s.questions.map((q) => <li key={q}>{q}</li>)}</ul>
            <textarea aria-label="your concept" className="mt-3 w-full rounded-lg border border-ink/20 p-3 text-sm" rows={3} value={own} onChange={(e) => setOwn(e.target.value)} placeholder="Your concept in a few lines" />
          </div>
        )}
        {error && <p role="alert" className="mt-2 text-sm text-red-700">{error}</p>}
        <ApproveBar approveLabel="Use this story" disabled={!(pick || own.trim())}
          onApprove={() => act(api.approve(film.id, "story", { choice: pick ?? own }))}
          onChanges={(c) => act(api.changes(film.id, "story", c))} />
      </div>
    );
  }
  return (
    <div>
      <h2 className="text-xl font-medium">Your script: {s.picked}</h2>
      <p className="mt-1 text-sm text-ink/60">Scene by scene, timed to the second.</p>
      {film.files?.includes("radio-cut.wav") && (
        <audio className="mt-4 w-full" controls preload="metadata" aria-label="Listen to the guide dialogue"
          src={fileUrl(film.id, "radio-cut.wav")} />
      )}
      <ol className="mt-4 space-y-2">
        {s.scenes.map((sc) => (
          <li key={sc.beat_id} className="rounded-lg border border-ink/10 bg-white p-3 text-sm">
            <span className="tabular-nums text-ink/50">{sc.start_s}–{sc.end_s}s</span> · {sc.text || sc.line || sc.notes}
          </li>
        ))}
      </ol>
      <details className="mt-3 text-sm"><summary className="cursor-pointer">Full script</summary><pre className="mt-2 whitespace-pre-wrap rounded bg-white p-3 text-xs">{s.script}</pre></details>
      {error && <p role="alert" className="mt-2 text-sm text-red-700">{error}</p>}
      <ApproveBar approveLabel="Approve the script" onApprove={() => act(api.approve(film.id, "story"))} onChanges={(c) => act(api.changes(film.id, "story", c))} />
    </div>
  );
}
