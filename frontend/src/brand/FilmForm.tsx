import { useState } from "react";
import { api } from "../api/client";
import { Button, Card } from "../components/ui";

type Opts = Record<string, unknown>;
// Defaults from docs/brand-experience.md#the-form; the backend validates and fills the rest.
const fields: { key: string; label: string; choices?: string[]; type?: "number" | "bool" | "text" | "list"; def: unknown }[] = [
  { key: "mode", label: "How we work with you", choices: ["assisted", "socratic"], def: "assisted" },
  { key: "length_s", label: "Length (seconds, max 60)", type: "number", def: 30 },
  { key: "platform", label: "Where it will run", choices: ["Instagram Reels", "TikTok", "YouTube", "YouTube Shorts", "LinkedIn", "TV / web"], def: "Instagram Reels" },
  { key: "quality", label: "Quality", choices: ["draft", "standard", "premium"], def: "standard" },
  { key: "voice", label: "Voice", choices: ["voiceover", "characters speak", "wordless"], def: "voiceover" },
  { key: "call_to_action", label: "Call to action", type: "text", def: "" },
  { key: "hook", label: "Hook in the first 2–3 seconds", type: "bool", def: true },
  { key: "captions", label: "Captions burned in", type: "bool", def: true },
  { key: "end_card", label: "End card with logo", type: "bool", def: true },
  { key: "things_to_avoid", label: "Things to avoid (comma separated)", type: "list", def: [] },
  { key: "budget_cap_usd", label: "Budget cap (USD, optional)", type: "number", def: "" },
];

export default function FilmForm({ onCreated }: { onCreated: (id: string) => void }) {
  const [idea, setIdea] = useState("");
  const [website, setWebsite] = useState("");
  const [kit, setKit] = useState<string | null>(null);
  const [opts, setOpts] = useState<Opts>({});
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function useSample() {
    const names = await api.recordedFilms();
    const f = await api.sampleForm(names[0]);
    setIdea(f.idea);
    setKit(String(f.brand.kit ?? ""));
    setOpts(f.options);
  }

  async function submit() {
    setBusy(true);
    setError(null);
    try {
      const brand = kit ? { kit } : { website };
      const { id } = await api.create({ idea, brand, options: opts });
      await api.run(id);
      onCreated(id);
    } catch (e) {
      setError(String(e instanceof Error ? e.message : e));
    } finally {
      setBusy(false);
    }
  }

  const set = (k: string, v: unknown) => setOpts((o) => {
    const n = { ...o };
    if (v === "" || v === undefined) delete n[k];
    else n[k] = v;
    return n;
  });

  return (
    <Card>
      <h2 className="font-medium">New film</h2>
      <p className="mt-1 text-sm text-ink/60">Two things are required. Everything else shows its default.</p>
      <label className="mt-4 block text-sm font-medium">What's the film about? <span className="text-red-700">*</span>
        <input aria-label="idea" className="mt-1 w-full rounded-lg border border-ink/20 px-3 py-2" value={idea} onChange={(e) => setIdea(e.target.value)} placeholder="A Diwali film for our candle brand about coming home" />
      </label>
      <label className="mt-3 block text-sm font-medium">Your brand: website link <span className="text-red-700">*</span>
        <input aria-label="website" className="mt-1 w-full rounded-lg border border-ink/20 px-3 py-2" value={kit ? `brand kit: ${kit}` : website} disabled={!!kit} onChange={(e) => setWebsite(e.target.value)} placeholder="https://brand.com" />
      </label>
      <details className="mt-4">
        <summary className="cursor-pointer text-sm">Options ({Object.keys(opts).length} changed)</summary>
        <div className="mt-3 grid gap-3 sm:grid-cols-2">
          {fields.map((f) => {
            const v = opts[f.key] ?? f.def;
            return (
              <label key={f.key} className="text-sm">
                {f.label}
                {f.choices ? (
                  <select className="mt-1 block w-full rounded border border-ink/20 px-2 py-1" value={String(v)} onChange={(e) => set(f.key, e.target.value)}>
                    {f.choices.map((c) => <option key={c}>{c}</option>)}
                  </select>
                ) : f.type === "bool" ? (
                  <input type="checkbox" className="ml-2" checked={Boolean(v)} onChange={(e) => set(f.key, e.target.checked)} />
                ) : (
                  <input className="mt-1 block w-full rounded border border-ink/20 px-2 py-1" type={f.type === "number" ? "number" : "text"}
                    value={Array.isArray(v) ? v.join(", ") : String(v ?? "")}
                    onChange={(e) => set(f.key, f.type === "number" ? (e.target.value ? Number(e.target.value) : "") : f.type === "list" ? e.target.value.split(",").map((x) => x.trim()).filter(Boolean) : e.target.value)} />
                )}
              </label>
            );
          })}
        </div>
      </details>
      {error && <p role="alert" className="mt-3 text-sm text-red-700">{error}</p>}
      <div className="mt-4 flex flex-wrap gap-2">
        <Button onClick={submit} disabled={busy || !idea.trim() || !(kit || website.trim())}>Make my film</Button>
        <Button kind="ghost" onClick={useSample}>Use the sample brand (Lumen &amp; Co.)</Button>
      </div>
    </Card>
  );
}
