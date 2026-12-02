import { useEffect, useState } from "react";
import { api, type Health, type RecordedFilm } from "./api/client";

const providers: { key: keyof Health["configured"]; label: string }[] = [
  { key: "llm", label: "Language model" },
  { key: "higgsfield", label: "Images and video" },
  { key: "elevenlabs", label: "Voice and music" },
  { key: "firecrawl", label: "Website reader (optional)" },
];

export default function App() {
  const [health, setHealth] = useState<Health | null>(null);
  const [film, setFilm] = useState<RecordedFilm | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api.health().then(setHealth).catch((e) => setError(String(e)));
    api
      .recordedFilms()
      .then((names) => (names[0] ? api.recordedFilm(names[0]) : null))
      .then(setFilm)
      .catch(() => setFilm(null));
  }, []);

  return (
    <main className="mx-auto max-w-3xl px-4 py-12">
      <h1 className="text-3xl font-semibold tracking-tight">TanRain Studio</h1>
      <p className="mt-2 text-ink/70">One line and a brand kit in. A checked film out.</p>

      {error && <p role="alert" className="mt-8 text-red-700">Can't reach the server: {error}</p>}

      {health && (
        <section className="mt-8 rounded-xl border border-ink/10 bg-white p-6">
          <h2 className="font-medium">
            Mode: <span data-testid="mode">{health.run_mode === "replay" ? "Replay (no cost)" : "Live"}</span>
          </h2>
          <ul className="mt-4 space-y-1 text-sm">
            {providers.map((p) => (
              <li key={p.key} className="flex justify-between">
                <span>{p.label}</span>
                <span className={health.configured[p.key] ? "text-green-700" : "text-ink/50"}>
                  {health.configured[p.key] ? "connected" : "not connected"}
                </span>
              </li>
            ))}
          </ul>
        </section>
      )}

      {film && (
        <section className="mt-6 rounded-xl border border-ink/10 bg-white p-6">
          <h2 className="font-medium">Recorded film: {film.state.film}</h2>
          <p className="mt-1 text-sm text-ink/70" data-testid="film-summary">
            {Object.keys(film.state.steps).length} steps recorded · {film.files.filter((f) => f.endsWith(".mp4")).length} clips
          </p>
        </section>
      )}
    </main>
  );
}
