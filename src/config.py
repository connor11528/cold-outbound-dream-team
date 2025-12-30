"""
Configuration management for Cold Outbound Dream Team.

Uses Pydantic Settings for type-safe environment variable handling.
"""

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # API Keys (Required)
    openai_api_key: SecretStr = Field(
        ...,
        description="OpenAI API key for LLM calls",
    )
    leadmagic_api_key: SecretStr = Field(
        ...,
        description="LeadMagic API key for lead enrichment",
    )
    instantly_api_key: SecretStr = Field(
        ...,
        description="Instantly API key for campaign management",
    )
    firecrawl_api_key: SecretStr = Field(
        ...,
        description="Firecrawl API key for web scraping",
    )
    ocean_api_key: SecretStr = Field(
        ...,
        description="Ocean.io API key for lookalike audience discovery",
    )
    heyreach_api_key: SecretStr = Field(
        ...,
        description="HeyReach API key for LinkedIn outbound campaigns",
    )
    octave_api_key: SecretStr = Field(
        ...,
        description="Octave API key for lead qualification, prospecting, and content",
    )
    octave_agent_oid: str | None = Field(
        default=None,
        description="Default Octave agent ID (oId) to use for operations",
    )

    # Model Configuration (Optional)
    supervisor_model: str = Field(
        default="gpt-5.1",
        description="Model for the supervisor agent",
    )
    agent_model: str = Field(
        default="gpt-4o-mini",
        description="Model for specialist agents",
    )

    # Application Settings (Optional)
    verbose: bool = Field(
        default=False,
        description="Enable verbose logging",
    )
    max_retries: int = Field(
        default=3,
        description="Maximum retries for API calls",
    )

    # API Base URLs
    leadmagic_base_url: str = Field(
        default="https://api.leadmagic.io/v1",
        description="LeadMagic API base URL",
    )
    instantly_base_url: str = Field(
        default="https://api.instantly.ai/api/v2",
        description="Instantly API v2 base URL",
    )
    firecrawl_base_url: str = Field(
        default="https://api.firecrawl.dev/v1",
        description="Firecrawl API base URL",
    )
    ocean_base_url: str = Field(
        default="https://api.ocean.io",
        description="Ocean.io API base URL",
    )
    heyreach_base_url: str = Field(
        default="https://api.heyreach.io/api/public",
        description="HeyReach API base URL",
    )
    octave_base_url: str = Field(
        default="https://app.octavehq.com/api/v2",
        description="Octave API v2 base URL",
    )


@lru_cache
def get_settings() -> Settings:
    """
    Get cached application settings.

    Returns:
        Settings: Application settings instance
    """
    return Settings()

