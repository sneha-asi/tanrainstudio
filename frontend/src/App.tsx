import { useEffect, useState } from "react";
import { api, useFilm, type FilmSummary, type Health } from "./api/client";
import StudioView from "./studio/StudioView";
import BrandView from "./brand/BrandView";
import FilmForm from "./brand/FilmForm";
import stargazingPreview from "./assets/stargazing-preview.jpg";

const providers: { key: keyof Health["configured"]; label: string }[] = [
  { key: "llm", label: "Language model" },
  { key: "higgsfield", label: "Images and video" },
  { key: "elevenlabs", label: "Voice and music" },
  { key: "firecrawl", label: "Website reader" },
];

type Workspace = "create" | "projects" | "setup";

export default function App() {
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
  const serviceList = health && (
    <ul className="service-list">
      {providers.map((p) => (
        <li key={p.key}>
          <span>{p.label}</span>
          <span className={health.configured[p.key] ? "service-on" : "service-off"}>{health.configured[p.key] ? "connected" : "not connected"}</span>
        </li>
      ))}
    </ul>
  );

  return (
    <div className="workspace-shell">
      <aside className="workspace-rail">
        <button className="workspace-logo" onClick={() => goTo("create")} aria-label="TanRain Studio home">
          <span className="logo-mark" aria-hidden="true"><i /><i /><i /></span>
          <strong>TanRain<span>STUDIO</span></strong>
        </button>
        <nav aria-label="Workspace">
          <button onClick={() => goTo("create")} aria-current={!filmId && workspace === "create" ? "page" : undefined}><span aria-hidden="true">＋</span>Create film</button>
          <button onClick={() => goTo("projects")} aria-current={filmId || workspace === "projects" ? "page" : undefined}><span aria-hidden="true">▤</span>Projects</button>
          <button onClick={() => goTo("setup")} aria-current={!filmId && workspace === "setup" ? "page" : undefined}><span aria-hidden="true">⦿</span>Connections</button>
        </nav>
      </aside>

      <main className="workspace-main">
        <header className="workspace-top">
          <div className="breadcrumb"><span>Workspace</span><span aria-hidden="true">/</span><strong>{filmId ? "Film workspace" : workspace === "create" ? "Create film" : workspace === "projects" ? "Projects" : "Connections"}</strong></div>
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
                <FilmForm onCreated={openFilm} />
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
                  <div className="workspace-panel-head"><h2>Connections</h2></div>
                  {serviceList}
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

          {!filmId && workspace === "setup" && (
            <section className="workspace-panel standalone-panel">
              <div className="workspace-panel-head"><h1>Connections</h1></div>
              {serviceList}
            </section>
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
              {view === "studio" ? <StudioView film={film} events={events} /> : <BrandView film={film} refresh={refresh} />}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
