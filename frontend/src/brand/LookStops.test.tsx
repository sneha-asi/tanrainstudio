import { render, screen } from "@testing-library/react";
import { CostStop, MoodboardStop } from "./LookStops";
import type { Film } from "../api/client";

const film = { id: "f1", state: { steps: {} } } as unknown as Film;
const stub = (body: unknown) => vi.stubGlobal("fetch", vi.fn(async () => new Response(JSON.stringify(body), { status: 200 })));

test("cost screen shows range, estimate and maximum", async () => {
  stub({ estimate: { shots: [{ beat: "01-01", seconds: 6, price: 1.04 }], estimate: 5.21, maximum: 15.63, quality: "720p", bill_estimate: 5.73 }, cost: { range: [6.15, 17.5] }, disclaimer: { text: "AI-generated film", placement: "end card" }, things_to_avoid: ["fire"], cap: 10, over_cap: false, plates_locked: true });
  render(<CostStop film={film} onDone={() => {}} />);
  expect(await screen.findByTestId("cost")).toHaveTextContent("$5.21");
  expect(screen.getByTestId("cost")).toHaveTextContent("$15.63");
  expect(screen.getByText("Approve and start filming")).toBeEnabled();
});

test("moodboard surfaces the story-object issue for the brand to decide", async () => {
  stub({ looks: [{ title: "Look A", text: "t" }], boards: [], style_prefix: "warm fairy lights", issue: { because: "M11", note: "names 'fairy lights'", repair: "ask the person" }, suggested_prefix: "cool dusk." });
  render(<MoodboardStop film={film} onDone={() => {}} />);
  expect(await screen.findByRole("alert")).toHaveTextContent("Use the suggestion");
});
