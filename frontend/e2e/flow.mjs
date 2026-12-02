// End-to-end in replay mode: brand form -> four stops -> film -> download.
// Needs the backend serving the built frontend:  REPLAY_DELAY=0.05 uvicorn backend.app:app --port 8000
// Run: node frontend/e2e/flow.mjs [http://localhost:8000] [screenshot-dir]
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright"); // global install or devDependency

const base = process.argv[2] ?? "http://localhost:8000";
const shots = process.argv[3];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
const step = async (name) => { console.log("✓", name); if (shots) await page.screenshot({ path: `${shots}/${name}.png`, fullPage: true }); };

await page.goto(base);
await page.getByRole("link", { name: "Start Now" }).first().click();
await page.getByRole("button", { name: "Examples", exact: true }).click();
await page.getByRole("heading", { name: "Video examples" }).waitFor();
if (await page.locator(".example-tile video").count() !== 3) throw new Error("Expected three example videos");
await page.getByRole("button", { name: "Create film", exact: true }).click();
await page.getByLabel("idea", { exact: true }).fill("A film about a brand that helps people feel brave");
await page.getByRole("button", { name: "Continue to brand kit" }).click();
await page.getByRole("heading", { name: "Add your brand kit" }).waitFor();
await page.getByLabel("Brand name on end card").waitFor();
await page.getByLabel("End-card call to action").waitFor();
await page.getByLabel("Spoken audio").selectOption("wordless");
if (!(await page.getByRole("button", { name: "Make my film" }).isDisabled())) throw new Error("Expected a brand kit before generation");
await page.getByRole("button", { name: "Edit prompt" }).click();
await page.getByText("Use the sample brand (Lumen & Co.)").click();
await page.getByText("Make my film").click();
await page.getByText("Pick your story").waitFor({ timeout: 60000 });
await page.getByRole("region", { name: "Production activity" }).waitFor();
await step("01-story-concepts");
await page.getByRole("button", { name: /Brave in the Dark/ }).click();
await page.getByText("Use this story").click();
await page.getByText("Approve the script").waitFor({ timeout: 60000 });
await step("02-script");
await page.getByText("Approve the script").click();
await page.getByText("Approve the look").waitFor({ timeout: 60000 });
await step("03-moodboard");
await page.getByText("Approve the look").click();
await page.getByText("Approve the storyboard").waitFor({ timeout: 60000 });
await step("04-storyboard");
await page.getByText("Approve the storyboard").click();
await page.getByText("Approve and start filming").waitFor({ timeout: 60000 });
await step("05-cost");
await page.getByText("Approve and start filming").click();
await page.getByRole("progressbar", { name: "Film progress" }).waitFor();
await page.getByRole("heading", { name: "Your film", exact: true }).waitFor({ timeout: 180000 });
await page.getByText("Download 16:9").waitFor({ timeout: 30000 });
await step("07-film");
await page.getByRole("button", { name: "Studio", exact: true }).click();
await page.getByText(/shot-doctor → colour match/).waitFor({ timeout: 10000 });
await page.getByText(/held frame from the hilltop take in replay/).waitFor();
await step("08-studio");
await browser.close();
console.log("e2e passed");
