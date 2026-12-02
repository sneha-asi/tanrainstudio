import { useEffect, useState } from "react";
import { api, fileUrl, type Film, type FilmEvent, type StepInfo } from "../api/client";
import { StatusDot, statusLabel } from "../components/ui";

function eventLine(e: FilmEvent): string | null {
  if (e.type === "step") return `${e.step} ${e.name}: ${statusLabel[e.status as string] ?? e.status}${e.note ? ` (${e.note})` : ""}`;
  if (e.type === "verdict") return `${e.check_id} ${e.pass === false ? "FAIL" : e.pass === null ? "—" : "pass"} · ${e.target}${e.note ? ` · ${e.note}` : ""}`;
  if (e.type === "repair") return `shot-doctor → ${e.repair} (${e.target}, attempt ${e.attempt}, because ${e.because})`;
  if (e.type === "stop") return `stop: ${e.stop} — waiting for the brand`;
  if (e.type === "film_done") return "film finished";
  if (e.type === "cost") return `cost: ${e.note}`;
  if (e.type === "cut") return `cut: ${e.note}`;
  return null;
}

export default function StudioView({ film, events }: { film: Film; events: FilmEvent[] }) {
  const [steps, setSteps] = useState<StepInfo[]>([]);
  useEffect(() => {
    api.steps().then(setSteps).catch(() => setSteps([]));
  }, []);
  const lines = events.map((e) => [e, eventLine(e)] as const).filter(([, l]) => l).slice(-500).reverse();
  const [selectedStep, setSelectedStep] = useState<number | null>(null);
  const [selectedAsset, setSelectedAsset] = useState<string | null>(null);
  const assets = (film.files ?? []).filter((path) =>
    /^(final|clips|storyboard|boards)\//.test(path) && /\.(mp4|jpg|jpeg|png|webp)$/i.test(path)
  ).sort((a, b) => assetOrder(a) - assetOrder(b));
  const asset = selectedAsset && assets.includes(selectedAsset) ? selectedAsset : assets[0];
  const activeStep = selectedStep ?? film.current?.step;
  const completed = steps.filter((step) => ["locked", "skipped"].includes(film.state.steps[String(step.id)]?.status)).length;
  const filtered = selectedStep === null ? lines : lines.filter(([event]) => Number(event.step) === selectedStep);
  const stepName = steps.find((s) => s.id === activeStep)?.name;

  return (
    <div className="editor-grid">
      <section className="editor-panel editor-steps">
        <div className="editor-panel-head">
          <h2>Steps</h2>
          <span>{completed}/{steps.length} complete</span>
        </div>
        <ol data-testid="step-list">
          {steps.map((s) => {
            const st = film.state.steps[String(s.id)] ?? { status: "waiting" };
            return (
              <li key={s.id}>
                <button aria-pressed={selectedStep === s.id} data-current={film.current?.step === s.id}
                  onClick={() => setSelectedStep(selectedStep === s.id ? null : s.id)}>
                  <StatusDot status={st.status} />
                  <span className="editor-step-title">{s.name}</span>
                  <span data-testid={`step-${s.id}`} className="editor-step-status">{statusLabel[st.status] ?? st.status}</span>
                </button>
              </li>
            );
          })}
        </ol>
      </section>

      <section className="editor-panel editor-viewer">
        <div className="editor-panel-head"><h2>Preview</h2><span>{asset ? asset.split("/").pop() : "No output yet"}</span></div>
        <div className="viewer-frame">
          {asset ? (/\.mp4$/i.test(asset)
            ? <video key={asset} controls playsInline preload="metadata" src={fileUrl(film.id, asset)} />
            : <img src={fileUrl(film.id, asset)} alt={asset.split("/").pop()} />)
            : <p>Boards and clips appear here as the harness creates them.</p>}
        </div>
        {assets.length > 1 && (
          <label className="asset-picker">Asset
            <select value={asset} onChange={(event) => setSelectedAsset(event.target.value)}>
              {assets.map((path) => <option key={path} value={path}>{path}</option>)}
            </select>
          </label>
        )}
      </section>

      <section className="editor-panel editor-log">
        <div className="editor-panel-head"><h2>Live check log</h2>
          {selectedStep !== null && <button onClick={() => setSelectedStep(null)}>All checks</button>}
        </div>
        {stepName && <p className="editor-log-context">{selectedStep !== null ? "Filtered to " : "Current step · "}{stepName}</p>}
        <ul data-testid="check-log">
          {filtered.map(([e, l], i) => (
            <li key={i} data-tone={e.type === "verdict" && e.pass === false ? "error" : e.type === "repair" ? "repair" : undefined}>{l}</li>
          ))}
        </ul>
        {!filtered.length && <p className="editor-log-context">No activity to show yet.</p>}
      </section>
    </div>
  );
}

function assetOrder(path: string) {
  if (path.startsWith("final/") && path.endsWith(".mp4")) return 0;
  if (path.startsWith("clips/")) return 1;
  if (path.startsWith("storyboard/")) return 2;
  return 3;
}
