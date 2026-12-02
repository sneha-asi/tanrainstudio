import { render, screen, fireEvent } from "@testing-library/react";
import App from "./App";

const health = {
  status: "ok",
  run_mode: "replay",
  llm_provider: "openai",
  llm_model: null,
  configured: { llm: false, higgsfield: true, elevenlabs: false, firecrawl: false },
};
const steps = [
  { id: 1, name: "Brief intake", plain: "", stage: "brief", approval: null, kind: "llm", check: "brief.md" },
  { id: 3, name: "Concept options", plain: "", stage: "brief", approval: "story", kind: "llm", check: "brief.md" },
];
const film = {
  id: "f1",
  state: { film: "f1", run_mode: "replay", options: {}, steps: { "1": { status: "locked" }, "3": { status: "needs_approval" } }, locks: {}, cost: { used: 0 } },
  current: { step: 3, status: "needs_approval", stop: "story" },
  files: [],
  form: { idea: "A film for our fairy lights" },
};
const routes: Record<string, unknown> = {
  "/api/health": health,
  "/api/films": [{ id: "f1", idea: "A film for our fairy lights", current: film.current }],
  "/api/steps": steps,
  "/api/films/f1": film,
  "/api/films/f1/log/events": [{ type: "verdict", check_id: "BR2", pass: false, target: "brief", time: "" }],
};

beforeEach(() => {
  vi.stubGlobal("fetch", vi.fn(async (url: string) => new Response(JSON.stringify(routes[url] ?? {}), { status: 200 })));
});

test("shows the run mode and which providers are connected", async () => {
  render(<App />);
  expect(await screen.findByTestId("mode")).toHaveTextContent("Replay (no cost)");
  expect(screen.getByText("Images and video").nextSibling).toHaveTextContent("connected");
});

test("studio view lists steps with live status and the check log", async () => {
  render(<App />);
  fireEvent.click(await screen.findByText("A film for our fairy lights"));
  fireEvent.click(await screen.findByText("Studio"));
  expect(await screen.findByTestId("step-3")).toHaveTextContent("waiting for you");
  expect(screen.getByTestId("step-1")).toHaveTextContent("done");
  expect(await screen.findByText(/BR2 FAIL/)).toBeInTheDocument();
});
