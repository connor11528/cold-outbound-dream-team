"""
LeadMagic API client for making HTTP requests.
"""

from typing import Any

import httpx

from src.config import get_settings


class LeadMagicClient:
    """HTTP client for LeadMagic API."""
    
    def __init__(self):
        """Initialize the LeadMagic client."""
        settings = get_settings()
        self.base_url = settings.leadmagic_base_url
        self.api_key = settings.leadmagic_api_key.get_secret_value()
        self.max_retries = settings.max_retries
    
    def _get_headers(self) -> dict[str, str]:
        """Get request headers with API key."""
        return {
            "X-API-Key": self.api_key,
            "Content-Type": "application/json",
        }
    
    def get(self, endpoint: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        Make a GET request to LeadMagic API.
        
        Args:
            endpoint: API endpoint (without base URL)
            params: Optional query parameters
            
        Returns:
            JSON response as dictionary
        """
        url = f"{self.base_url}{endpoint}"
        
        with httpx.Client(timeout=30.0) as client:
            response = client.get(
                url,
                headers=self._get_headers(),
                params=params,
            )
            response.raise_for_status()
            return response.json()
    
    def post(self, endpoint: str, data: dict[str, Any]) -> dict[str, Any]:
        """
        Make a POST request to LeadMagic API.
        
        Args:
            endpoint: API endpoint (without base URL)
            data: Request body as dictionary
            
        Returns:
            JSON response as dictionary
        """
        url = f"{self.base_url}{endpoint}"
        
        with httpx.Client(timeout=30.0) as client:
            response = client.post(
                url,
                headers=self._get_headers(),
                json=data,
            )
            response.raise_for_status()
            return response.json()


# Singleton instance
_client: LeadMagicClient | None = None


def get_leadmagic_client() -> LeadMagicClient:
    """Get or create the LeadMagic client singleton."""
    global _client
    if _client is None:
        _client = LeadMagicClient()
    return _client

