import { browserReplay } from "./mode";
import { replayFile, replayRequest } from "./browserReplay";

// Typed client for the backend API (docs/lld.md §11).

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

export type StepInfo = { id: number; name: string; plain: string; stage: string; approval: string | null; kind: string; check: string | null };
export type StepState = { status: string; attempt?: number; note?: string | null; stop?: string };
export type Current = { step: number; status: string; stop: string | null } | null;
export type Cost = { range?: [number, number]; estimate?: number; maximum?: number; approved?: number; used: number; cap?: number | null; bill?: number };
export type FilmState = {
  film: string;
  run_mode: string;
  options: Record<string, unknown>;
  steps: Record<string, StepState>;
  locks: Record<string, string>;
  cost: Cost;
};
export type Film = { id: string; state: FilmState; current: Current; files: string[]; form: { idea?: string; options?: Record<string, unknown> } };
export type FilmSummary = { id: string; idea: string; current: Current };
export type FilmEvent = { type: string; time: string; [k: string]: unknown };

const apiBase = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");
const apiUrl = (path: string) => `${apiBase}/api${path}`;

async function req<T>(path: string, init?: RequestInit): Promise<T> {
  if (browserReplay) return replayRequest(path, init) as Promise<T>;
  const r = await fetch(apiUrl(path), init);
  if (!r.ok) {
    let msg = `${r.status}`;
    try {
      msg = (await r.json()).detail ?? msg;
    } catch {
      /* not json */
    }
    throw new Error(msg);
  }
  return r.json() as Promise<T>;
}
const get = <T,>(p: string) => req<T>(p);
const post = <T,>(p: string, body?: unknown) =>
  req<T>(p, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body ?? {}) });

export const fileUrl = (film: string, path: string) => browserReplay ? replayFile(path) : apiUrl(`/films/${encodeURIComponent(film)}/files/${path}`);

export const api = {
  health: () => get<Health>("/health"),
  recordedFilms: () => get<string[]>("/replay/films"),
  recordedFilm: (name: string) => get<RecordedFilm>(`/replay/films/${encodeURIComponent(name)}`),
  sampleForm: (name: string) => get<{ idea: string; brand: Record<string, unknown>; options: Record<string, unknown> }>(`/replay/films/${encodeURIComponent(name)}/form`),
  steps: () => get<StepInfo[]>("/steps"),
  films: () => get<FilmSummary[]>("/films"),
  film: (id: string) => get<Film>(`/films/${id}`),
  create: (form: unknown) => post<{ id: string }>("/films", form),
  leaveOut: (id: string, beat: string) => post(`/films/${id}/shots/${encodeURIComponent(beat)}/leave-out`),
  run: (id: string) => post<{ started: boolean }>(`/films/${id}/run`),
  stop: <T,>(id: string, stop: string) => get<T>(`/films/${id}/stops/${stop}`),
  approve: (id: string, stop: string, body: { choice?: string; note?: string } = {}) => post(`/films/${id}/stops/${stop}/approve`, body),
  changes: (id: string, stop: string, comment: string) => post(`/films/${id}/stops/${stop}/changes`, { comment }),
  log: <T = FilmEvent,>(id: string, name: string) => get<T[]>(`/films/${id}/log/${name}`),
  readSite: (url: string) => post<Record<string, unknown>>("/brand/read", { url }),
  previewChange: (id: string, change: unknown) => post<{ steps: { id: number; name: string }[]; cost: number; shots: string[] }>(`/films/${id}/changes/preview`, change),
  applyChange: (id: string, change: unknown) => post(`/films/${id}/changes/apply`, change),
  downloads: (id: string) => get<{ name: string; path: string; label: string }[]>(`/films/${id}/downloads`),
};

/** Live film: refetches on every server event (SSE). */
import { useEffect, useState, useCallback } from "react";
export function useFilm(id: string | null) {
  const [film, setFilm] = useState<Film | null>(null);
  const [events, setEvents] = useState<FilmEvent[]>([]);
  const refresh = useCallback(() => {
    if (id) api.film(id).then(setFilm).catch(() => setFilm(null));
  }, [id]);
  useEffect(() => {
    setEvents([]);
    setFilm(null);
    if (!id) return;
    let active = true;
    let timer: ReturnType<typeof setTimeout> | undefined;
    const load = () => api.film(id).then((result) => { if (active) setFilm(result); }).catch(() => {});
    const history = () => api.log(id, "events").then((result) => {
      if (active && Array.isArray(result)) {
        setEvents((current) => {
          const seen = new Set(result.map((event) => JSON.stringify(event)));
          return [...result, ...current.filter((event) => !seen.has(JSON.stringify(event)))];
        });
      }
    }).catch(() => {});
    void load();
    void history();
    const stream = browserReplay || typeof EventSource === "undefined" ? null : new EventSource(apiUrl(`/films/${id}/events`));
    if (stream) {
      stream.addEventListener("hello", () => { void load(); void history(); });
      stream.onmessage = (message) => {
        const event = JSON.parse(message.data) as FilmEvent;
        setEvents((current) => [...current, event]);
        if (!timer) timer = setTimeout(() => {
          timer = undefined;
          void load();
        }, 100);
      };
    }
    const poll = setInterval(() => {
      if (!stream || stream.readyState !== EventSource.OPEN) { void load(); void history(); }
    }, browserReplay ? 350 : 2000);
    return () => {
      active = false;
      clearInterval(poll);
      clearTimeout(timer);
      stream?.close();
    };
  }, [id]);
  return { film, events, refresh };
}
