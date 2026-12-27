"""Application configuration loaded from environment and optional .env file."""

from __future__ import annotations

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


ROOT_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # LLM configuration
    llm_provider: str = "anthropic"
    anthropic_api_key: str = ""
    openai_api_key: str = ""
    gemini_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"

    llm_fast_model: str = "claude-haiku-4-5-20251001"
    llm_synthesis_model: str = "claude-sonnet-4-6"
    llm_audit_model: str = "claude-sonnet-4-6"

    # Scholarly API polite headers / keys (optional; NCBI PubMed/PMC works free without keys)
    openalex_api_key: str = ""
    openalex_mailto: str = ""
    pubmed_api_key: str = ""

    # Cost guardrails
    default_standard_max_cost_usd: float = 1.00
    default_deep_max_cost_usd: float = 3.50

    # Storage paths
    data_dir: Path = ROOT_DIR / "data"
    cache_dir: Path = ROOT_DIR / "data" / "cache"
    db_path: Path = ROOT_DIR / "data" / "atlas.db"

    # Server
    host: str = "127.0.0.1"
    port: int = 8742

    def has_active_api_key(self) -> bool:
        provider = self.llm_provider.lower()
        if provider == "anthropic":
            return bool(self.anthropic_api_key.strip())
        if provider == "openai":
            return bool(self.openai_api_key.strip())
        if provider == "gemini":
            return bool(self.gemini_api_key.strip())
        if provider == "openai_compatible":
            return bool(self.openai_base_url.strip())
        return False


settings = Settings()
