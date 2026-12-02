import data from "../assets/browser-replay/checkpoints.json";
import landscape from "../assets/stargazing-film.mp4";
import portrait from "../assets/browser-replay/stargazing-portrait.mp4";
import type { Film, FilmEvent, StepInfo } from "./client";

type Checkpoint = { film: Film; review: Record<string, unknown> | null; events: FilmEvent[] };
type Draft = { form: Film["form"]; checkpoint: number; readyAt: number };

const checkpoints = data.checkpoints as unknown as Checkpoint[];
const steps = data.steps as StepInfo[];
const assets = import.meta.glob<string>("../assets/browser-replay/*.jpg", { eager: true, import: "default" });
const storageKey = "tanrain-browser-replay-v1";
const drafts = loadDrafts();
const downloads = [
  { name: "film_16x9.mp4", path: "final/film_16x9.mp4", label: "16:9" },
  { name: "film_9x16.mp4", path: "final/film_9x16.mp4", label: "9:16" },
];

function loadDrafts(): Record<string, Draft> {
  try { return JSON.parse(sessionStorage.getItem(storageKey) ?? "{}"); }
  catch { return {}; }
}

function save() {
  try { sessionStorage.setItem(storageKey, JSON.stringify(drafts)); }
  catch { /* The replay still works for the current page. */ }
}

export function replayFile(path: string): string {
  if (path === downloads[0].path) return landscape;
  if (path === downloads[1].path) return portrait;
  return assets[`../assets/browser-replay/${path.replace(/\//g, "_")}`] ?? "";
}

function current(id: string, draft: Draft): Film {
  const playback = draft.checkpoint >= 0 && Date.now() >= draft.readyAt;
  const stage = checkpoints[playback ? draft.checkpoint : Math.max(0, draft.checkpoint - 1)];
  const next = stage.film.current;
  let active = next;
  const status = { ...stage.film.state.steps };

  if (!playback) {
    const number = draft.checkpoint > 0 ? (next?.step ?? 0) + 1 : 1;
    active = { step: number, status: "running", stop: null };
    status[String(number)] = { status: "running" };
  }
  const files = stage.film.files.filter((file) => replayFile(file) || file === "audio/final/music_1.mp3");
  return {
    ...stage.film, id, form: draft.form, current: active, files,
    state: { ...stage.film.state, film: id, steps: status,
      options: { ...stage.film.state.options, ...draft.form.options }, cost: { ...stage.film.state.cost, used: 0 } },
  };
}

export async function replayRequest(path: string, init?: RequestInit): Promise<unknown> {
  if (path === "/health") return { status: "ok", run_mode: "replay", llm_provider: "openai", llm_model: null, configured: {} };
  if (path === "/replay/films") return ["stargazing"];
  if (path === "/replay/films/stargazing/form") return data.form;
  if (path === "/steps") return steps;
  if (path === "/films") {
    if (init?.method === "POST") {
      const form = JSON.parse(String(init.body)) as Film["form"];
      const id = crypto.randomUUID();
      drafts[id] = { form, checkpoint: -1, readyAt: 0 };
      save();
      return { id };
    }
    return Object.entries(drafts).map(([id, draft]) => ({ id, idea: draft.form.idea, current: current(id, draft).current }));
  }

  const [, id, tail] = path.match(/^\/films\/([^/]+)(?:\/(.*))?$/) ?? [];
  const draft = drafts[id];
  if (!draft) throw new Error("This demo project is unavailable.");
  if (!tail) return current(id, draft);
  if (tail === "run") {
    if (draft.checkpoint < 0) {
      draft.checkpoint = 0;
      draft.readyAt = Date.now() + 1400;
      save();
    }
    return { started: true };
  }

  const phase = Math.max(0, draft.checkpoint);
  const stage = checkpoints[phase];
  const ready = Date.now() >= draft.readyAt;
  if (tail === "log/events") {
    if (ready) return stage.events;
    const previous = checkpoints[phase - 1]?.events ?? [];
    const difference = stage.events.slice(previous.length);
    const fraction = Math.max(0, Math.min(1, 1 - (draft.readyAt - Date.now()) / 1400));
    return [...previous, ...difference.slice(0, Math.floor(difference.length * fraction))];
  }
  if (tail === "downloads") return ready && !stage.film.current ? downloads : [];
  const [, stop, action] = tail.match(/^stops\/([^/]+)(?:\/(approve))?$/) ?? [];
  if (!ready || !stop || stop !== stage.film.current?.stop) throw new Error("That review is unavailable.");
  if (action === "approve") {
    draft.checkpoint += 1;
    draft.readyAt = Date.now() + 1400;
    save();
    return { approved: true };
  }
  const review = stage.review;
  if (phase === 0 && review && Array.isArray(review.options)) {
    const recorded = review.options.find((option) => option.title === "Brave in the Dark");
    return { ...review, options: recorded ? [recorded] : review.options };
  }
  return review;
}
