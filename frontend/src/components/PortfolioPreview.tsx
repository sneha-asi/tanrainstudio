import FeaturedFilm from "./FeaturedFilm";
import deck from "../assets/tanrain-studio-deck.pdf";
import film from "../assets/stargazing-film.mp4";
import poster from "../assets/stargazing-preview.jpg";
import moodboard from "../assets/tanrain-moodboard.jpg";
import storyboard from "../assets/stargazing-storyboard.jpg";
import characters from "../assets/stargazing-character-sheet.jpg";

const boards = [
  { label: "Visual development moodboard", file: moodboard },
  { label: "Stargazing storyboard", file: storyboard },
  { label: "Stargazing character sheets", file: characters },
];

export default function PortfolioPreview() {
  return (
    <main className="workspace-body portfolio-preview">
      <header className="portfolio-header">
        <strong>TanRain Studio</strong>
        <a href={deck} target="_blank" rel="noreferrer">Studio deck ↗</a>
      </header>
      <section className="workspace-intro">
        <p className="demo-caption">Portfolio preview</p>
        <h1>One studio for the whole AI film.</h1>
        <p>Watch a finished sample and explore the boards behind it. The interactive film workspace runs with the connected backend.</p>
      </section>
      <section className="featured-film" aria-labelledby="portfolio-demo">
        <div className="featured-viewer"><video controls playsInline poster={poster} src={film} preload="metadata" /></div>
        <div className="featured-details">
          <p className="demo-caption">Brand film sample</p>
          <h2 id="portfolio-demo">Stargazing</h2>
          <p>A 30-second film for the fictional Lumen &amp; Co. Ambience and music by ElevenLabs.</p>
          <a href={film} download>Download the film ↓</a>
        </div>
      </section>
      <div className="mt-6"><FeaturedFilm /></div>
      <h2 className="examples-section-title">Moodboards and storyboards</h2>
      <div className="examples-grid">
        {boards.map(({ label, file }) => (
          <figure className="example-tile example-board" key={label}>
            <a href={file} target="_blank" rel="noreferrer"><img src={file} alt={label} loading="lazy" /></a>
            <figcaption>{label}</figcaption>
          </figure>
        ))}
      </div>
      <p className="workspace-muted">Brands we’ve worked with</p>
      <ul className="brand-roll"><li>BlinkMoney</li><li>Akunka</li></ul>
    </main>
  );
}
