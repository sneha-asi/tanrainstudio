import { render, screen } from "@testing-library/react";
import App from "./App";

const health = {
  status: "ok",
  run_mode: "replay",
  llm_provider: "openai",
  llm_model: null,
  configured: { llm: false, higgsfield: true, elevenlabs: false, firecrawl: false },
};
const film = { name: "stargazing", state: { film: "stargazing-friends", steps: { "1": { status: "locked" } } }, files: ["clips/a.mp4"] };

beforeEach(() => {
  vi.stubGlobal("fetch", vi.fn(async (url: string) => {
    const body = url.endsWith("/health") ? health : url.endsWith("/replay/films") ? ["stargazing"] : film;
    return new Response(JSON.stringify(body), { status: 200 });
  }));
});

test("shows the run mode and which providers are connected", async () => {
  render(<App />);
  expect(await screen.findByTestId("mode")).toHaveTextContent("Replay (no cost)");
  expect(screen.getByText("Images and video").nextSibling).toHaveTextContent("connected");
});

test("shows the recorded film", async () => {
  render(<App />);
  expect(await screen.findByTestId("film-summary")).toHaveTextContent("1 steps recorded · 1 clips");
});
