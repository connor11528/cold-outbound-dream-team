"""
HeyReach API client for making HTTP requests.
"""

from typing import Any

import httpx

from src.config import get_settings


class HeyReachClient:
    """HTTP client for HeyReach API."""
    
    def __init__(self):
        """Initialize the HeyReach client."""
        settings = get_settings()
        self.base_url = settings.heyreach_base_url
        self.api_key = settings.heyreach_api_key.get_secret_value()
        self.max_retries = settings.max_retries
    
    def _get_headers(self) -> dict[str, str]:
        """Get request headers with API key."""
        return {
            "X-API-KEY": self.api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
    
    def get(
        self,
        endpoint: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Make a GET request to HeyReach API.
        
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
            
            # Handle empty responses
            if not response.content:
                return {"success": True}
            
            return response.json()
    
    def post(self, endpoint: str, data: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        Make a POST request to HeyReach API.
        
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
                json=data or {},
            )
            response.raise_for_status()
            
            # Handle empty responses
            if not response.content:
                return {"success": True}
            
            # Handle numeric responses (like count)
            try:
                return response.json()
            except Exception:
                return {"result": response.text}
    
    def delete(
        self,
        endpoint: str,
        data: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Make a DELETE request to HeyReach API.
        
        Args:
            endpoint: API endpoint (without base URL)
            data: Optional request body
            
        Returns:
            JSON response as dictionary
        """
        url = f"{self.base_url}{endpoint}"
        
        with httpx.Client(timeout=30.0) as client:
            response = client.request(
                "DELETE",
                url,
                headers=self._get_headers(),
                json=data or {},
            )
            response.raise_for_status()
            
            if not response.content:
                return {"success": True}
            
            return response.json()


# Singleton instance
_client: HeyReachClient | None = None


def get_heyreach_client() -> HeyReachClient:
    """Get or create the HeyReach client singleton."""
    global _client
    if _client is None:
        _client = HeyReachClient()
    return _client

