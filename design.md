# TanRain Studio design

TanRain is a workspace for making and checking short brand films. A producer should be able to see the next decision, the evidence behind it, and whether the film is ready to deliver without learning how the pipeline is implemented.

## Landing page

The home page opens with the deck’s promise, a short description of the approval-led workflow, and a **Start Now** link. The featured short film sits above the client list. A dim storyboard image supplies visual texture in the hero. The boards and review controls stay in the workspace behind **Start Now**.

## Workspace

| Region | Purpose |
| --- | --- |
| Navigation rail | Create a film, reopen a project, or browse video examples. The active destination stays visible. A header control can collapse the rail to icons on desktop and hide it on phones. |
| Header | Identifies the workspace and exposes the operating mode. Replay has no provider spend. |
| Canvas | Holds the brief on a new project and the current approval or export on an open film. |
| Home inspector | Opens the recorded Stargazing demo, recent projects, video examples, and the studio client list. Its image comes from the recorded storyboard. |
| Studio | Keeps the ordered steps, an asset viewer, and the live check log next to each other. Select a step to filter its activity. |

The brief starts with a prompt and then asks for the brand kit. Duration, layout, and quality remain visible in a settings bar. Spoken audio, product emphasis, brand name, CTA, and website are explicit brief inputs. Production opens in **Review**, with actual server events, progress, and approval requests. The producer can move into **Studio** to inspect evidence without changing the active approval. The review surface retains the four decision areas of story, look, storyboard, and cost. Story includes both concept selection and script approval. A pending human decision stays visible through the existing review controls.

## Visual language

Use dark, cold blues with cyan for the primary action and selected states. Let production stills supply the natural color. Use thin rules, open space, and restrained corner rounding. Pair status colors with a text label.

| Role | Color |
| --- | --- |
| Dark / light backgrounds | `#03111A` / `#EAF6F8` |
| Primary accent / accent on light | `#2FD4F0` / `#0B6C8C` |
| Highlight scale | `#9FF0FF` · `#5CC8E8` · `#2FA8F0` |
| Text on dark | `#EAF6F8` · `#9FC3CF` · `#6F95A3` |
| Text on light | `#04202C` · `#3B5A66` |
| Dark cards / dividers | `#062433` / `#11394A` |
| Light dividers | `#B9D6DF` |

Use Inter Tight for headings and body, with headings at 500–600 weight and tight spacing. Use DM Mono for compact labels and check output. Keep copy calm and direct.

> One studio for the whole AI film, where the AI does the craft and you keep the taste.

> The AI never hands out the answer. It asks until you decide, then locks it.


## Interaction and accessibility

- Keep action labels concrete. Use **Run demo**, **Approve the script**, and **Download**.
- Keep browser video and audio controls, visible keyboard focus, labeled regions, and semantic buttons for actions.
- Show actual files in the viewer and use an explicit empty state until an asset exists. Keep event details and repair reasons visible.
- Keep the desktop rail at the side. On narrow screens it becomes a top row and the viewer stacks above steps and logs. Long project titles truncate in lists and wrap in the project heading.
- Reuse the existing checks, routes, approvals, and provider modes. The workspace is a view over the same film state used for replay and live generation.

Show the portfolio film and its YouTube player above the recorded Stargazing shots. A direct YouTube link stays available beside the player. The examples page runs only Stargazing through the harness.

## Acceptance

Open the recorded brief, progress through approvals, switch between Review and Studio, watch check events, and export the film. At desktop width, the creation brief and recorded demo sit side by side. At phone width, navigation, film actions, status, and preview remain visible without horizontal page scrolling.
