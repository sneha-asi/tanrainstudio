import { useState } from "react";
import { api, type Film } from "../api/client";
import { Button, usd } from "../components/ui";

type Preview = { character: string; steps: { id: number; name: string }[]; shots: string[]; unchanged_shots: string[]; cost: number };

export default function ChangeDialog({ film, onDone }: { film: Film; onDone: () => void }) {
  const [name, setName] = useState("");
  const [text, setText] = useState("");
  const [p, setP] = useState<Preview | null>(null);
  const [error, setError] = useState<string | null>(null);
  const change = { kind: "character", name, text };
  return (
    <details className="mt-6 rounded-lg border border-ink/10 bg-white p-4 text-sm">
      <summary className="cursor-pointer font-medium">Change a character</summary>
      <div className="mt-3 grid gap-2 sm:grid-cols-[10rem_1fr]">
        <input aria-label="character" className="rounded border border-ink/20 px-2 py-1" placeholder="Name, e.g. NOOR" value={name} onChange={(e) => { setName(e.target.value); setP(null); }} />
        <input aria-label="new look" className="rounded border border-ink/20 px-2 py-1" placeholder="How they should look now (your words, used exactly)" value={text} onChange={(e) => { setText(e.target.value); setP(null); }} />
      </div>
      {error && <p role="alert" className="mt-2 text-red-700">{error}</p>}
      {p && (
        <p className="mt-3" data-testid="change-preview">
          Re-films {p.shots.length} shot(s) ({p.shots.join(", ")}) and their reference images for about <b>{usd(p.cost)}</b>. Shots {p.unchanged_shots.join(", ")} stay as they are.
        </p>
      )}
      <div className="mt-3 flex gap-2">
        <Button kind="ghost" disabled={!name || !text} onClick={() => api.previewChange(film.id, change).then((x) => { setP(x as unknown as Preview); setError(null); }).catch((e) => setError(e.message))}>Preview</Button>
        <Button disabled={!p} onClick={() => api.applyChange(film.id, change).then(onDone).catch((e) => setError(e.message))}>Apply ({p ? usd(p.cost) : "—"})</Button>
      </div>
    </details>
  );
}
