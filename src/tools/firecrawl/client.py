"""
Firecrawl API client for making HTTP requests.
"""

from typing import Any

import httpx

from src.config import get_settings


class FirecrawlClient:
    """HTTP client for Firecrawl API."""
    
    def __init__(self):
        """Initialize the Firecrawl client."""
        settings = get_settings()
        self.base_url = settings.firecrawl_base_url
        self.api_key = settings.firecrawl_api_key.get_secret_value()
        self.max_retries = settings.max_retries
    
    def _get_headers(self) -> dict[str, str]:
        """Get request headers with API key."""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
    
    def post(self, endpoint: str, data: dict[str, Any]) -> dict[str, Any]:
        """
        Make a POST request to Firecrawl API.
        
        Args:
            endpoint: API endpoint (without base URL)
            data: Request body as dictionary
            
        Returns:
            JSON response as dictionary
        """
        url = f"{self.base_url}{endpoint}"
        
        with httpx.Client(timeout=60.0) as client:
            response = client.post(
                url,
                headers=self._get_headers(),
                json=data,
            )
            response.raise_for_status()
            return response.json()


# Singleton instance
_client: FirecrawlClient | None = None


def get_firecrawl_client() -> FirecrawlClient:
    """Get or create the Firecrawl client singleton."""
    global _client
    if _client is None:
        _client = FirecrawlClient()
    return _client

