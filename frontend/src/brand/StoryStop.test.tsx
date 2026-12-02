import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import StoryStop from "./StoryStop";
import type { Film } from "../api/client";

const film = { id: "f1", current: { step: 3, status: "needs_approval", stop: "story" } } as unknown as Film;
const story = {
  phase: "concept",
  options: [
    { title: "Clouded Over", premise: "p1", story: "s1", hook: "" },
    { title: "Brave in the Dark", premise: "p2", story: "s2", hook: "" },
  ],
  questions: [], picked: null, script: null, scenes: [],
};

test("the brand picks a concept and the pick is sent as theirs", async () => {
  const calls: [string, RequestInit | undefined][] = [];
  vi.stubGlobal("fetch", vi.fn(async (url: string, init?: RequestInit) => {
    calls.push([url, init]);
    return new Response(JSON.stringify(url.endsWith("/stops/story") ? story : { approved: 3 }), { status: 200 });
  }));
  const onDone = vi.fn();
  render(<StoryStop film={film} onDone={onDone} />);
  const cards = await screen.findAllByTestId("concept");
  expect(cards).toHaveLength(2);
  expect(screen.getByText("Use this story")).toBeDisabled();
  fireEvent.click(screen.getByText("Brave in the Dark"));
  fireEvent.click(screen.getByText("Use this story"));
  await waitFor(() => expect(onDone).toHaveBeenCalled());
  const approve = calls.find(([u]) => u.endsWith("/approve"))!;
  expect(JSON.parse(String(approve[1]!.body))).toEqual({ choice: "Brave in the Dark" });
});

test("socratic mode shows questions, not concepts", async () => {
  vi.stubGlobal("fetch", vi.fn(async () => new Response(JSON.stringify({ ...story, options: [], questions: ["Who is it for?"] }), { status: 200 })));
  render(<StoryStop film={film} onDone={() => {}} />);
  expect(await screen.findByText("Who is it for?")).toBeInTheDocument();
  expect(screen.queryAllByTestId("concept")).toHaveLength(0);
});
