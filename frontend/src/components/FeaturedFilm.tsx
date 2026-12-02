import { useState } from "react";

const videoId = "lQ7AFK3zEjs";
const watchUrl = `https://www.youtube.com/watch?v=${videoId}`;

export default function FeaturedFilm() {
  const [playing, setPlaying] = useState(false);

  return (
    <section className="featured-film" aria-labelledby="featured-film-title">
      <div className="featured-viewer">
        {playing ? (
          <iframe title="The photo booth short film" src={`https://www.youtube-nocookie.com/embed/${videoId}?autoplay=1&rel=0`}
            allow="autoplay; encrypted-media; picture-in-picture; web-share" allowFullScreen />
        ) : (
          <button className="featured-play" onClick={() => setPlaying(true)} aria-label="Play the featured film">
            <img src={`https://i.ytimg.com/vi/${videoId}/hqdefault.jpg`} alt="" />
            <span aria-hidden="true">▶</span>
          </button>
        )}
      </div>
      <div className="featured-details">
        <p className="demo-caption">Featured work</p>
        <h2 id="featured-film-title">The photo booth</h2>
        <p>A short film by Tanisha Parhi about a promise to take a picture together.</p>
        <a href={watchUrl} target="_blank" rel="noreferrer">Watch on YouTube ↗</a>
      </div>
    </section>
  );
}
