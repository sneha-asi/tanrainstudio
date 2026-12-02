import { StrictMode, useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'
import PortfolioPreview from './components/PortfolioPreview'

function Site() {
  const [inStudio, setInStudio] = useState(() => window.location.pathname.startsWith('/studio'));

  useEffect(() => {
    const update = () => setInStudio(window.location.pathname.startsWith('/studio'));
    window.addEventListener('popstate', update);
    return () => window.removeEventListener('popstate', update);
  }, []);

  function navigate(studio: boolean) {
    window.history.pushState(null, '', studio ? '/studio' : '/');
    setInStudio(studio);
    window.scrollTo(0, 0);
  }

  return inStudio ? <App onHome={() => navigate(false)} /> : <PortfolioPreview onStart={(event) => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    navigate(true);
  }} />;
}

createRoot(document.getElementById('root')!).render(
  <StrictMode><Site /></StrictMode>,
)
