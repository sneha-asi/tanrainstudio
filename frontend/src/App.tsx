import { useEffect, useState } from "react";
import { api, useFilm, type FilmSummary, type Health } from "./api/client";
import { Button, Card } from "./components/ui";
import StudioView from "./studio/StudioView";
import BrandView from "./brand/BrandView";
import FilmForm from "./brand/FilmForm";

const providers: { key: keyof Health["configured"]; label: string }[] = [
  { key: "llm", label: "Language model" },
  { key: "higgsfield", label: "Images and video" },
  { key: "elevenlabs", label: "Voice and music" },
  { key: "firecrawl", label: "Website reader (optional)" },
];

export default function App() {
  const [health, setHealth] = useState<Health | null>(null);
  const [films, setFilms] = useState<FilmSummary[]>([]);
  const [filmId, setFilmId] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [view, setView] = useState<"brand" | "studio">("brand");
  const { film, events, refresh } = useFilm(filmId);

  useEffect(() => {
    api.health().then(setHealth).catch((e) => setError(String(e)));
    api.films().then(setFilms).catch(() => setFilms([]));
  }, []);

  async function startSample() {
    const names = await api.recordedFilms();
    const form = await api.sampleForm(names[0]);
    const { id } = await api.create(form);
    await api.run(id);
    setFilmId(id);
  }

  return (
    <main className="mx-auto max-w-6xl px-4 py-8">
      <header className="flex flex-wrap items-baseline justify-between gap-2">
        <div>
          <h1 className="text-3xl font-semibold tracking-tight">TanRain Studio</h1>
          <p className="mt-1 text-ink/70">One line and a brand kit in. A checked film out.</p>
        </div>
        {health && (
          <p className="text-sm">
            Mode: <span data-testid="mode">{health.run_mode === "replay" ? "Replay (no cost)" : "Live"}</span>
          </p>
        )}
      </header>

      {error && <p role="alert" className="mt-8 text-red-700">Can't reach the server: {error}</p>}

      {!filmId && (
        <div className="mt-8 grid gap-4 md:grid-cols-2">
          <div className="md:col-span-2"><FilmForm onCreated={setFilmId} /></div>
          <Card>
            <h2 className="font-medium">Your films</h2>
            <div className="mt-3 flex gap-2">
              <Button kind="ghost" onClick={startSample}>Quick start: sample film (replay)</Button>
            </div>
            <ul className="mt-4 space-y-1 text-sm">
              {films.map((f) => (
                <li key={f.id}>
                  <button className="underline" onClick={() => setFilmId(f.id)}>{f.idea || f.id}</button>
                </li>
              ))}
            </ul>
          </Card>
          {health && (
            <Card>
              <h2 className="font-medium">Providers</h2>
              <ul className="mt-3 space-y-1 text-sm">
                {providers.map((p) => (
                  <li key={p.key} className="flex justify-between">
                    <span>{p.label}</span>
                    <span className={health.configured[p.key] ? "text-green-700" : "text-ink/50"}>
                      {health.configured[p.key] ? "connected" : "not connected"}
                    </span>
                  </li>
                ))}
              </ul>
            </Card>
          )}
        </div>
      )}

      {filmId && film && (
        <div className="mt-6">
          <div className="mb-4 flex items-center gap-3">
            <button className="text-sm underline" onClick={() => setFilmId(null)}>← all films</button>
            <h2 className="text-lg font-medium">{film.form.idea}</h2>
          </div>
          <nav className="mb-4 flex gap-1 text-sm">
            {(["brand", "studio"] as const).map((v) => (
              <button key={v} onClick={() => setView(v)} className={`rounded-lg px-3 py-1.5 ${view === v ? "bg-ink text-paper" : "hover:bg-ink/5"}`}>
                {v === "brand" ? "Brand" : "Studio"}
              </button>
            ))}
          </nav>
          {view === "studio" ? <StudioView film={film} events={events} /> : <BrandView film={film} refresh={refresh} />}
        </div>
      )}
    </main>
  );
}
