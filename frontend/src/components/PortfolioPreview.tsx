import FeaturedFilm from "./FeaturedFilm";
import deck from "../assets/tanrain-studio-deck.pdf";
import film from "../assets/stargazing-film.mp4";
import storyboards from "../assets/stargazing-storyboard.jpg";

export default function PortfolioPreview({ onStart }: { onStart: (event: React.MouseEvent<HTMLAnchorElement>) => void }) {
  return (
    <main className="studio-landing">
      <header className="landing-nav">
        <a className="landing-wordmark" href="/"><span aria-hidden="true">▰</span>TanRain Studio</a>
        <div className="landing-nav-links">
          <a href="#work">Our work</a>
          <a className="landing-start" href="/studio" onClick={onStart}>Start Now <span aria-hidden="true">↗</span></a>
        </div>
      </header>

      <section className="landing-hero">
        <img className="landing-texture" src={storyboards} alt="" />
        <div className="landing-hero-copy">
          <p className="demo-caption">AI film studio</p>
          <h1>One studio for the whole AI film.</h1>
          <p className="landing-deck-line">AI does the craft. <em>You keep the taste.</em></p>
          <p className="landing-support">Bring a brief and a brand kit. Build a short film with approvals for the story, look, storyboard, and production cost.</p>
          <div className="landing-actions">
            <a className="landing-start" href="/studio" onClick={onStart}>Start Now <span aria-hidden="true">↗</span></a>
            <a className="landing-secondary" href={deck} target="_blank" rel="noreferrer">View studio deck ↗</a>
          </div>
        </div>
      </section>

      <section id="work" className="landing-work" aria-labelledby="landing-work-title">
        <div className="landing-section-head">
          <h2 id="landing-work-title">Selected work</h2>
          <a href={film} target="_blank" rel="noreferrer">Watch the Stargazing sample ↗</a>
        </div>
        <FeaturedFilm />
      </section>

      <section className="landing-brands" aria-labelledby="landing-brands-title">
        <h2 id="landing-brands-title">Brands we’ve worked with</h2>
        <ul><li>BlinkMoney</li><li>Akunka</li></ul>
      </section>
    </main>
  );
}
