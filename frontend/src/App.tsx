import { browserReplay } from "./api/mode";
import { useEffect, useState } from "react";
import { api, useFilm, type FilmSummary, type Health } from "./api/client";
import StudioView from "./studio/StudioView";
import BrandView from "./brand/BrandView";
import FilmForm from "./brand/FilmForm";
import FeaturedFilm from "./components/FeaturedFilm";
import deck from "./assets/tanrain-studio-deck.pdf";
import moodboard from "./assets/tanrain-moodboard.jpg";
import characterSheet from "./assets/stargazing-character-sheet.jpg";
import storyboard from "./assets/stargazing-storyboard.jpg";
import openingClip from "./assets/stargazing-opening.mp4";
import lightClip from "./assets/stargazing-light.mp4";
import hilltopClip from "./assets/stargazing-hilltop.mp4";
import stargazingPreview from "./assets/stargazing-preview.jpg";

const examples = [
  { title: "The hill path", name: "Opening shot", clip: openingClip },
  { title: "The lights come on", name: "Story turn", clip: lightClip },
  { title: "Under the stars", name: "Hilltop sequence", clip: hilltopClip },
];

type Workspace = "create" | "projects" | "examples";

export default function App({ onHome }: { onHome?: () => void }) {
  const [railCollapsed, setRailCollapsed] = useState(false);
  const [health, setHealth] = useState<Health | null>(null);
  const [films, setFilms] = useState<FilmSummary[]>([]);
  const [filmId, setFilmId] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [workspace, setWorkspace] = useState<Workspace>("create");
  const [view, setView] = useState<"brand" | "studio">("brand");
  const [starting, setStarting] = useState(false);
  const { film: loadedFilm, events, refresh } = useFilm(filmId);
  const film = loadedFilm?.id === filmId ? loadedFilm : null;

  function refreshProjects() {
    api.films().then(setFilms).catch(() => setFilms([]));
  }

  useEffect(() => {
    api.health().then(setHealth).catch((e) => setError(String(e)));
    refreshProjects();
  }, []);

  function openFilm(id: string) {
    setView("brand");
    setFilmId(id);
    refreshProjects();
  }

  function goTo(next: Workspace) {
    setFilmId(null);
    setWorkspace(next);
    if (next === "projects") refreshProjects();
  }

  async function startSample() {
    setStarting(true);
    setError(null);
    try {
      const names = await api.recordedFilms();
      const form = await api.sampleForm(names[0]);
      const { id } = await api.create(form);
      await api.run(id);
      openFilm(id);
    } catch (e) {
      setError(String(e instanceof Error ? e.message : e));
    } finally {
      setStarting(false);
    }
  }

  const projectList = (
    <ul className="project-list">
      {films.map((f) => (
        <li key={f.id}>
          <button onClick={() => openFilm(f.id)}>
            <span className="project-icon" aria-hidden="true">▤</span>
            <span className="project-title">{f.idea || f.id}</span>
            <span aria-hidden="true">↗</span>
          </button>
        </li>
      ))}
    </ul>
  );

  return (
    <div className="workspace-shell" data-rail-collapsed={railCollapsed}>
      <aside className="workspace-rail" id="workspace-rail">
        <button className="workspace-logo" onClick={onHome ?? (() => goTo("create"))} aria-label="TanRain Studio home">
          <span className="logo-mark" aria-hidden="true"><i /><i /><i /></span>
          <strong>TanRain<span>STUDIO</span></strong>
        </button>
        <nav aria-label="Workspace">
          <button onClick={() => goTo("create")} aria-label="Create film" aria-current={!filmId && workspace === "create" ? "page" : undefined}><span aria-hidden="true">＋</span><span className="rail-text">Create film</span></button>
          <button onClick={() => goTo("projects")} aria-label="Projects" aria-current={filmId || workspace === "projects" ? "page" : undefined}><span aria-hidden="true">▤</span><span className="rail-text">Projects</span></button>
          <button onClick={() => goTo("examples")} aria-label="Examples" aria-current={!filmId && workspace === "examples" ? "page" : undefined}><span aria-hidden="true">▶</span><span className="rail-text">Examples</span></button>
        </nav>
      </aside>

      <main className="workspace-main">
        <header className="workspace-top">
          <div className="breadcrumb"><button className="rail-toggle" aria-controls="workspace-rail" aria-expanded={!railCollapsed}
            aria-label={railCollapsed ? "Expand sidebar" : "Minimize sidebar"} title={railCollapsed ? "Expand sidebar" : "Minimize sidebar"}
            onClick={() => setRailCollapsed(!railCollapsed)}>◫</button><span>Workspace</span><span aria-hidden="true">/</span><strong>{filmId ? "Film workspace" : workspace === "create" ? "Create film" : workspace === "projects" ? "Projects" : "Examples"}</strong></div>
          {health && <span className="mode-chip" data-testid="mode"><i />{health.run_mode === "replay" ? "Replay (no cost)" : "Live"}</span>}
        </header>
        <div className="workspace-body">
          {error && <p role="alert" className="workspace-error">{error}</p>}

          {!filmId && workspace === "create" && (
            <div className="workspace-grid">
              <div className="workspace-primary">
                <section className="workspace-intro">
                  <h1>Make a brand film</h1>
                  <p>Start with an idea and a brand kit. Review the story, look, storyboard, and cost as your film takes shape.</p>
                </section>
                {health?.run_mode === "replay" && <p className="mb-4 text-sm text-ink/60">{browserReplay ? "Try your brief and settings. This browser demo replays the recorded Stargazing approvals and export." : "Replay uses the recorded Stargazing film to demonstrate the workflow."}</p>}
                <FilmForm onCreated={openFilm} allowWebsiteRead={health?.run_mode === "live"} />
              </div>
              <aside className="workspace-inspector" aria-label="Demo and recent films">
                <section className="demo-panel">
                  <img src={stargazingPreview} alt="Hilltop scene from the Stargazing storyboard" />
                  <div className="demo-copy">
                    <p className="demo-caption">Recorded demo</p>
                    <h2>Stargazing</h2>
                    <p>Follow a brand film from brief through checks and final export.</p>
                    {health?.run_mode === "replay" && <button disabled={starting} onClick={startSample}>{starting ? "Opening…" : "Run demo"} <span aria-hidden="true">→</span></button>}
                  </div>
                </section>
                <section className="workspace-panel">
                  <div className="workspace-panel-head"><h2>Recent films</h2><button onClick={() => goTo("projects")}>View all</button></div>
                  {films.length ? projectList : <p className="workspace-muted">Your films will appear here.</p>}
                </section>
                <section className="workspace-panel">
                  <div className="workspace-panel-head"><h2>Video examples</h2><button onClick={() => goTo("examples")}>Browse →</button></div>
                  <p className="workspace-muted">Watch a TanRain short film and three shots from the Stargazing demo.</p>
                </section>
                <section className="workspace-panel">
                  <div className="workspace-panel-head"><h2>Brands we’ve worked with</h2></div>
                  <ul className="brand-roll"><li>BlinkMoney</li><li>Akunka</li></ul>
                </section>
              </aside>
            </div>
          )}

          {!filmId && workspace === "projects" && (
            <section className="workspace-panel standalone-panel">
              <div className="workspace-panel-head"><h1>Your films</h1><button onClick={() => goTo("create")}>New film →</button></div>
              {films.length ? projectList : <p className="workspace-muted">Create your first film to start a project.</p>}
            </section>
          )}

          {!filmId && workspace === "examples" && (
            <div>
              <section className="workspace-intro">
                <h1>Video examples</h1>
                <p>Watch a TanRain short film or explore the shots from our runnable demo.</p>
              </section>
              <p className="mb-4"><a className="back-link" href={deck} target="_blank" rel="noreferrer">Open the TanRain Studio deck ↗</a></p>
              <FeaturedFilm />
              <h2 className="examples-section-title">Stargazing · Recorded shots</h2>
              <div className="examples-grid">
                {examples.map((example) => (
                  <article className="example-tile" key={example.title}>
                    <video controls playsInline preload="metadata" aria-label={example.title} src={example.clip} />
                    <div><h2>{example.title}</h2><p>{example.name}</p></div>
                  </article>
                ))}
              </div>
              <h2 className="examples-section-title">Moodboards and storyboards</h2>
              <div className="examples-grid">
                {[
                  { title: "Visual development moodboard", image: moodboard },
                  { title: "Stargazing character sheets", image: characterSheet },
                  { title: "Stargazing storyboard", image: storyboard },
                ].map((asset) => (
                  <figure className="example-tile example-board" key={asset.title}>
                    <a href={asset.image} target="_blank" rel="noreferrer" aria-label={`Open ${asset.title}`}>
                      <img src={asset.image} alt={asset.title} loading="lazy" />
                    </a>
                    <figcaption>{asset.title}</figcaption>
                  </figure>
                ))}
              </div>
              {health?.run_mode === "replay" && <button className="examples-run" disabled={starting} onClick={startSample}>{starting ? "Opening…" : "Run full demo →"}</button>}
            </div>
          )}

          {filmId && !film && <p className="workspace-muted" role="status">Opening film…</p>}
          {filmId && film && (
            <div>
              <div className="film-heading">
                <button className="back-link" onClick={() => goTo("projects")}>← Projects</button>
                <h1>{film.form.idea || film.id}</h1>
                <nav className="film-tabs" aria-label="Film views">
                  {(["brand", "studio"] as const).map((v) => (
                    <button key={v} onClick={() => setView(v)} aria-pressed={view === v}>{v === "brand" ? "Review" : "Studio"}</button>
                  ))}
                </nav>
              </div>
              {view === "studio" ? <StudioView film={film} events={events} /> : <BrandView film={film} events={events} refresh={refresh} />}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
