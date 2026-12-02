import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'
import PortfolioPreview from './components/PortfolioPreview'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    {import.meta.env.VITE_PORTFOLIO_PREVIEW === "true" ? <PortfolioPreview /> : <App />}
  </StrictMode>,
)
