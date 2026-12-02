import { useState } from "react";
import { api } from "../api/client";
import { Button, Card } from "../components/ui";

type Opts = Record<string, unknown>;
// Defaults from docs/brand-experience.md#the-form; the backend validates and fills the rest.
const fields: { key: string; label: string; choices?: string[]; type?: "number" | "bool" | "text" | "list"; def: unknown }[] = [
  { key: "mode", label: "How we work with you", choices: ["assisted", "socratic"], def: "assisted" },
  { key: "platform", label: "Where it will run", choices: ["Instagram Reels", "TikTok", "YouTube", "YouTube Shorts", "LinkedIn", "TV / web"], def: "Instagram Reels" },
  { key: "audio_source", label: "Audio provider", choices: ["elevenlabs", "seedance"], def: "elevenlabs" },
  { key: "music_mood", label: "Music direction (optional)", type: "text", def: "" },
  { key: "hook", label: "Hook in the first 2–3 seconds", type: "bool", def: true },
  { key: "captions", label: "Captions burned in", type: "bool", def: true },
  { key: "end_card", label: "End card with logo", type: "bool", def: true },
  { key: "things_to_avoid", label: "Things to avoid (comma separated)", type: "list", def: [] },
  { key: "budget_cap_usd", label: "Budget cap (USD, optional)", type: "number", def: "" },
];

export default function FilmForm({ onCreated, allowWebsiteRead = false }: { onCreated: (id: string) => void; allowWebsiteRead?: boolean }) {
  const [phase, setPhase] = useState<"idea" | "brand">("idea");
  const [idea, setIdea] = useState("");
  const [website, setWebsite] = useState("");
  const [kit, setKit] = useState<string | null>(null);
  const [opts, setOpts] = useState<Opts>({});
  const [voiceAssignments, setVoiceAssignments] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [readingSite, setReadingSite] = useState(false);

  async function readWebsite() {
    setReadingSite(true);
    setError(null);
    try {
      const draft = await api.readSite(website.trim());
      setKit(Object.entries(draft)
        .filter(([key, value]) => key !== "missing" && value && (!Array.isArray(value) || value.length > 0))
        .map(([key, value]) => `${key.replace(/_/g, " ")}: ${Array.isArray(value) ? value.join(", ") : value}`).join("\n"));
    } catch (e) {
      setError(String(e instanceof Error ? e.message : e));
    } finally {
      setReadingSite(false);
    }
  }

  async function useSample() {
    setError(null);
    try {
      const names = await api.recordedFilms();
      const f = await api.sampleForm(names[0]);
      setIdea(f.idea);
      setWebsite(String(f.brand.website ?? ""));
      setKit(String(f.brand.kit ?? ""));
      setOpts(f.options);
      setPhase("brand");
    } catch {
      setError("The sample brief could not be loaded.");
    }
  }

  async function submit() {
    setBusy(true);
    setError(null);
    try {
      const brand = { kit: kit?.trim() || undefined, website: website.trim() || undefined };
      const voiceIds: Record<string, string> = {};
      for (const line of voiceAssignments.split("\n").filter((line) => line.trim())) {
        const [speaker, id, extra] = line.split("=").map((part) => part.trim());
        if (!speaker || !id || extra !== undefined) throw new Error("Enter one Speaker = voice ID per line.");
        voiceIds[speaker] = id;
      }
      const { id } = await api.create({ idea, brand, options: { ...opts, voice_ids: voiceIds } });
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
    <Card className="film-form">
      <div className="brief-settings" aria-label="Film settings">
        <label>Duration (seconds)
          <input type="number" min={6} max={60} value={String(opts.length_s ?? 30)}
            onChange={(e) => set("length_s", e.target.value ? Number(e.target.value) : "")} />
        </label>
        <label>Layout
          <select value={Array.isArray(opts.aspect_ratios) ? opts.aspect_ratios.join(",") : ""}
            onChange={(e) => set("aspect_ratios", e.target.value ? e.target.value.split(",") : "")}>
            <option value="">Match platform</option>
            <option value="16:9">16:9 landscape</option>
            <option value="9:16">9:16 portrait</option>
            <option value="1:1">1:1 square</option>
            <option value="4:5">4:5 portrait</option>
            <option value="16:9,9:16">Landscape + portrait</option>
          </select>
        </label>
        <label>Quality
          <select value={String(opts.quality ?? "standard")} onChange={(e) => set("quality", e.target.value)}>
            <option value="draft">Draft</option><option value="standard">Standard</option><option value="premium">Premium</option>
          </select>
        </label>
      </div>
      <div className="brief-sequence" aria-label="Brief stages">
        <span aria-current={phase === "idea" ? "step" : undefined}>01 · Film idea</span>
        <span aria-current={phase === "brand" ? "step" : undefined}>02 · Brand kit</span>
      </div>
      {phase === "idea" ? (
        <>
          <h2>What film are we making?</h2>
          <label className="mt-3 block text-sm font-medium">Describe your film
            <textarea aria-label="idea" className="mt-1 w-full rounded-lg border border-ink/20 px-3 py-3"
              rows={3} value={idea} onChange={(e) => setIdea(e.target.value)}
              placeholder="A Diwali film for our candle brand about coming home" />
          </label>
        </>
      ) : (
        <>
          <h2>Add your brand kit</h2>
          <p className="mt-1 text-sm text-ink/60">Share a website, paste your guidelines, or attach a text file.</p>
          <label className="mt-3 block text-sm font-medium">Brand website
            <input aria-label="website" className="mt-1 w-full rounded-lg border border-ink/20 px-3 py-2" value={website} onChange={(e) => setWebsite(e.target.value)} placeholder="https://brand.com" />
          </label>
          {allowWebsiteRead && <Button kind="ghost" disabled={readingSite || !/^https?:\/\//.test(website.trim())}
            onClick={readWebsite}>{readingSite ? "Reading website…" : "Draft kit from website"}</Button>}
          <label className="mt-3 block text-sm font-medium">Written brand kit
            <textarea className="mt-1 w-full rounded-lg border border-ink/20 px-3 py-2" rows={3}
              value={kit ?? ""} onChange={(e) => setKit(e.target.value)} placeholder="Brand identity, product facts, and visual guidelines" />
          </label>
          <label className="mt-2 block text-sm text-ink/70">Attach a text kit (.txt or .md)
            <input className="mt-1 block max-w-full" type="file" accept=".txt,.md,text/plain,text/markdown"
              onChange={async (e) => {
                const file = e.target.files?.[0];
                if (!file) return;
                try {
                  setKit(await file.text());
                  setError(null);
                } catch {
                  setError("The brand kit could not be read.");
                }
              }} />
          </label>
        </>
      )}
      <div className="mt-4 grid gap-3 sm:grid-cols-2">
        <label className="text-sm">Spoken audio
          <select className="mt-1 block w-full rounded border border-ink/20 px-2 py-1" value={String(opts.voice ?? "voiceover")} onChange={(e) => set("voice", e.target.value)}>
            <option value="wordless">No dialogue</option>
            <option value="characters speak">Character dialogue</option>
            <option value="voiceover">Narration</option>
          </select>
        </label>
        <label className="text-sm">Product emphasis
          <select className="mt-1 block w-full rounded border border-ink/20 px-2 py-1" value={String(opts.product_display ?? "in use")} onChange={(e) => set("product_display", e.target.value)}>
            <option value="hero">Product is the hero</option>
            <option value="in use">Show it in use</option>
            <option value="subtle">Subtle placement</option>
            <option value="not at all">Keep it off-screen</option>
          </select>
        </label>
        {phase === "brand" && <>
          <label className="text-sm">Brand name on end card
            <input className="mt-1 w-full rounded border border-ink/20 px-2 py-1" maxLength={100} value={String(opts.brand_name ?? "")}
              onChange={(e) => set("brand_name", e.target.value)} placeholder="Lumen & Co." />
          </label>
          <label className="text-sm">End-card call to action
            <input className="mt-1 w-full rounded border border-ink/20 px-2 py-1" value={String(opts.call_to_action ?? "")}
              onChange={(e) => set("call_to_action", e.target.value)} placeholder="Shop the fairy lights" />
          </label>
        </>}
      </div>
      <details className="mt-4">
        <summary className="cursor-pointer text-sm">Advanced settings</summary>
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
        <label className="mt-3 block text-sm">
          ElevenLabs voice assignments (one Speaker = voice ID per line)
          <textarea className="mt-1 block w-full rounded border border-ink/20 px-2 py-1"
            value={voiceAssignments} onChange={(e) => setVoiceAssignments(e.target.value)} />
        </label>
      </details>
      {error && <p role="alert" className="mt-3 text-sm text-red-700">{error}</p>}
      <div className="mt-4 flex flex-wrap gap-2">
        {phase === "idea" ? (
          <Button onClick={() => setPhase("brand")} disabled={idea.trim().length < 3}>Continue to brand kit →</Button>
        ) : (
          <>
            <Button onClick={submit} disabled={busy || !(kit?.trim() || website.trim()) || Number(opts.length_s ?? 30) < 6 || Number(opts.length_s ?? 30) > 60}>
              {busy ? "Starting film…" : "Make my film"}
            </Button>
            <Button kind="ghost" onClick={() => setPhase("idea")}>← Edit prompt</Button>
          </>
        )}
        {phase === "idea" && <Button kind="ghost" onClick={useSample}>Use the sample brand (Lumen &amp; Co.)</Button>}
      </div>
    </Card>
  );
}
