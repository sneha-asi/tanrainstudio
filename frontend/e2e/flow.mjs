// End-to-end in replay mode: brand form -> four stops -> a shot decision -> film -> download.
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
await page.getByText("Use the sample brand (Lumen & Co.)").click();
await page.getByText("Make my film").click();
await page.getByText("Pick your story").waitFor({ timeout: 60000 });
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
await page.getByText(/Leave it out/).waitFor({ timeout: 120000 });
await step("06-shot-decision");
await page.getByText(/Leave it out/).click();
await page.getByRole("heading", { name: "Your film" }).waitFor({ timeout: 180000 });
await page.getByText("Download 16:9").waitFor({ timeout: 30000 });
await step("07-film");
await page.getByRole("button", { name: "Studio", exact: true }).click();
await page.getByText(/shot-doctor → colour match/).waitFor({ timeout: 10000 });
await step("08-studio");
await browser.close();
console.log("e2e passed");
