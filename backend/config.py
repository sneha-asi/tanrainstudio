"""Settings from environment variables. Secrets are read here and nowhere else.

Secret values never leave this module except as the headers an adapter sends to its
own provider. Anything shown to the browser uses `Settings.public()`.
"""
from pathlib import Path
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

REPO = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")

    # replay: serve a recorded run, no network, no credits. live: call real providers.
    run_mode: Literal["replay", "live"] = "replay"
    cors_origins: list[str] = ["http://localhost:5173"]
    replay_film: str = "stargazing"

    films_dir: Path = REPO / "films"
    fixtures_dir: Path = REPO / "fixtures" / "replay"
    skills_dir: Path = REPO / "skills"

    llm_provider: Literal["openai", "anthropic"] = "openai"
    llm_model: str = ""                      # set per deployment; no model is hard-coded

    openai_api_key: SecretStr | None = None
    anthropic_api_key: SecretStr | None = None
    higgsfield_api_key: SecretStr | None = None   # "key_id:key_secret"
    elevenlabs_api_key: SecretStr | None = None
    firecrawl_api_key: SecretStr | None = None

    higgsfield_concurrency: int = 3
    budget_overrun_pause: float = 1.25       # pause when spend reaches approved estimate x this
    fee_multiplier: float = 1.10             # bill = credits used x this (docs/pricing.md)
    max_attempts_per_shot: int = 3
    replay_delay: float = 0.35              # seconds per replayed step, so progress is visible; 0 in tests

    def public(self) -> dict:
        """What the browser may see: modes and which providers are configured, never values."""
        return {
            "run_mode": self.run_mode,
            "llm_provider": self.llm_provider,
            "llm_model": self.llm_model or None,
            "configured": {
                "llm": bool(self.openai_api_key if self.llm_provider == "openai" else self.anthropic_api_key),
                "higgsfield": bool(self.higgsfield_api_key),
                "elevenlabs": bool(self.elevenlabs_api_key),
                "firecrawl": bool(self.firecrawl_api_key),
            },
        }


def get_settings() -> Settings:
    return Settings()
