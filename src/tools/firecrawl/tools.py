"""
Firecrawl API tools for CrewAI agents.

These tools wrap the Firecrawl API endpoints for use by agents.
"""

from typing import Any

from crewai.tools import tool

from src.tools.firecrawl.client import get_firecrawl_client


@tool("Scrape Web Page")
def scrape_url(
    url: str,
    formats: list[str] | None = None,
    only_main_content: bool = True,
) -> dict[str, Any]:
    """
    Scrape content from a single web page.
    
    Args:
        url: The URL to scrape
        formats: Content formats to return (default: ["markdown"])
                 Options: "markdown", "html", "rawHtml", "links", "screenshot"
        only_main_content: If True, extract only main content (default True)
        
    Returns:
        Scraped content in requested formats with metadata.
        
    Example:
        {
            "success": true,
            "data": {
                "markdown": "# Company Name\n\nWe are a leading...",
                "metadata": {
                    "title": "Company - Home",
                    "description": "...",
                    "language": "en"
                }
            }
        }
    """
    client = get_firecrawl_client()
    
    if formats is None:
        formats = ["markdown"]
    
    return client.post("/scrape", {
        "url": url,
        "formats": formats,
        "onlyMainContent": only_main_content,
    })


@tool("Map Website URLs")
def map_website(
    url: str,
    search: str | None = None,
    limit: int = 100,
    include_subdomains: bool = False,
) -> dict[str, Any]:
    """
    Discover all URLs on a website (sitemap discovery).
    
    Args:
        url: The base URL of the website to map
        search: Optional search term to filter URLs
        limit: Maximum number of URLs to return (default 100)
        include_subdomains: Whether to include subdomains (default False)
        
    Returns:
        List of discovered URLs on the website.
        
    Example:
        {
            "success": true,
            "links": [
                "https://example.com/",
                "https://example.com/about",
                "https://example.com/products",
                "https://example.com/contact"
            ]
        }
    """
    client = get_firecrawl_client()
    
    data = {
        "url": url,
        "limit": limit,
        "includeSubdomains": include_subdomains,
    }
    
    if search:
        data["search"] = search
    
    return client.post("/map", data)


@tool("Extract Structured Data")
def extract_data(
    url: str,
    schema: dict[str, Any],
    prompt: str | None = None,
) -> dict[str, Any]:
    """
    Extract structured data from a web page using a schema.
    
    Args:
        url: The URL to extract data from
        schema: JSON schema defining the data structure to extract
        prompt: Optional prompt to guide extraction
        
    Returns:
        Extracted data matching the provided schema.
        
    Example schema:
        {
            "type": "object",
            "properties": {
                "company_name": {"type": "string"},
                "description": {"type": "string"},
                "contact_email": {"type": "string"}
            }
        }
        
    Example return:
        {
            "success": true,
            "data": {
                "company_name": "Acme Inc",
                "description": "Leading provider of...",
                "contact_email": "info@acme.com"
            }
        }
    """
    client = get_firecrawl_client()
    
    data: dict[str, Any] = {
        "url": url,
        "formats": ["json"],
    }
    
    # Add schema as extract format
    json_format = {"type": "json", "schema": schema}
    if prompt:
        json_format["prompt"] = prompt
    
    data["formats"] = [json_format]
    
    return client.post("/scrape", data)


@tool("Scrape Company Info")
def scrape_company_info(url: str) -> dict[str, Any]:
    """
    Scrape company information from a website homepage.
    
    This is a specialized scraping tool that extracts common company info
    like name, description, contact details, and social links.
    
    Args:
        url: Company website URL
        
    Returns:
        Structured company information extracted from the website.
        
    Example:
        {
            "company_name": "Acme Inc",
            "description": "We provide innovative solutions...",
            "industry": "Technology",
            "contact_email": "contact@acme.com",
            "phone": "+1-555-123-4567",
            "social_links": {
                "linkedin": "https://linkedin.com/company/acme",
                "twitter": "https://twitter.com/acme"
            }
        }
    """
    client = get_firecrawl_client()
    
    schema = {
        "type": "object",
        "properties": {
            "company_name": {
                "type": "string",
                "description": "The company's official name"
            },
            "description": {
                "type": "string",
                "description": "Brief description of what the company does"
            },
            "industry": {
                "type": "string",
                "description": "The industry or sector the company operates in"
            },
            "contact_email": {
                "type": "string",
                "description": "Main contact email address"
            },
            "phone": {
                "type": "string",
                "description": "Main phone number"
            },
            "address": {
                "type": "string",
                "description": "Physical address or headquarters location"
            },
            "social_links": {
                "type": "object",
                "properties": {
                    "linkedin": {"type": "string"},
                    "twitter": {"type": "string"},
                    "facebook": {"type": "string"},
                },
                "description": "Social media profile URLs"
            },
        }
    }
    
    result = client.post("/scrape", {
        "url": url,
        "formats": [
            {"type": "json", "schema": schema}
        ],
        "onlyMainContent": False,
    })
    
    # Extract the structured data from the response
    if result.get("success") and result.get("data"):
        return result["data"]
    
    return result


# Export all tools as a list for easy agent assignment
firecrawl_tools = [
    scrape_url,
    map_website,
    extract_data,
    scrape_company_info,
]

