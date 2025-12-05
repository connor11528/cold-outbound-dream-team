"""
Instantly API v2 client for making HTTP requests.
"""

from typing import Any

import httpx

from src.config import get_settings


class InstantlyClient:
    """HTTP client for Instantly API v2."""
    
    def __init__(self):
        """Initialize the Instantly client."""
        settings = get_settings()
        self.base_url = settings.instantly_base_url
        self.api_key = settings.instantly_api_key.get_secret_value()
        self.max_retries = settings.max_retries
    
    def _get_headers(self) -> dict[str, str]:
        """Get request headers with API key."""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
    
    def get(
        self,
        endpoint: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Make a GET request to Instantly API.
        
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
        Make a POST request to Instantly API.
        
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
    
    def patch(self, endpoint: str, data: dict[str, Any]) -> dict[str, Any]:
        """
        Make a PATCH request to Instantly API.
        
        Args:
            endpoint: API endpoint (without base URL)
            data: Request body as dictionary
            
        Returns:
            JSON response as dictionary
        """
        url = f"{self.base_url}{endpoint}"
        
        with httpx.Client(timeout=30.0) as client:
            response = client.patch(
                url,
                headers=self._get_headers(),
                json=data,
            )
            response.raise_for_status()
            return response.json()
    
    def delete(self, endpoint: str) -> dict[str, Any]:
        """
        Make a DELETE request to Instantly API.
        
        Args:
            endpoint: API endpoint (without base URL)
            
        Returns:
            JSON response as dictionary
        """
        url = f"{self.base_url}{endpoint}"
        
        with httpx.Client(timeout=30.0) as client:
            response = client.delete(
                url,
                headers=self._get_headers(),
            )
            response.raise_for_status()
            return response.json()


# Singleton instance
_client: InstantlyClient | None = None


def get_instantly_client() -> InstantlyClient:
    """Get or create the Instantly client singleton."""
    global _client
    if _client is None:
        _client = InstantlyClient()
    return _client

