// Typed client for the backend API (docs/lld.md §11). M0: health and replay fixtures.

export type Health = {
  status: "ok";
  run_mode: "replay" | "live";
  llm_provider: "openai" | "anthropic";
  llm_model: string | null;
  configured: { llm: boolean; higgsfield: boolean; elevenlabs: boolean; firecrawl: boolean };
};

export type RecordedFilm = {
  name: string;
  state: { film: string; steps: Record<string, { status: string }> };
  files: string[];
};

async function get<T>(path: string): Promise<T> {
  const r = await fetch(`/api${path}`);
  if (!r.ok) throw new Error(`${path}: ${r.status}`);
  return r.json() as Promise<T>;
}

export const api = {
  health: () => get<Health>("/health"),
  recordedFilms: () => get<string[]>("/replay/films"),
  recordedFilm: (name: string) => get<RecordedFilm>(`/replay/films/${encodeURIComponent(name)}`),
};
