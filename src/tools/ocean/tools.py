"""
Ocean.io API tools for CrewAI agents.

These tools enable lookalike audience discovery - finding similar
companies and people to expand your outreach list.
"""

from typing import Any

from crewai.tools import tool

from src.tools.ocean.client import get_ocean_client


@tool("Search Lookalike Companies")
def search_lookalike_companies(
    similar_to_domains: list[str] | None = None,
    industries: list[str] | None = None,
    company_sizes: list[str] | None = None,
    countries: list[str] | None = None,
    technologies: list[str] | None = None,
    limit: int = 50,
) -> dict[str, Any]:
    """
    Find companies similar to given domains or matching specific criteria.
    
    This is the core lookalike discovery tool - give it example companies
    and it will find similar ones to expand your target list.
    
    Args:
        similar_to_domains: List of company domains to find lookalikes for
                           (e.g., ["stripe.com", "shopify.com"])
        industries: Filter by industries (e.g., ["SaaS", "Fintech"])
        company_sizes: Filter by size (e.g., ["11-50", "51-200", "201-500"])
        countries: Filter by country codes (e.g., ["us", "uk", "de"])
        technologies: Filter by technologies used (e.g., ["Salesforce", "HubSpot"])
        limit: Number of companies to return (max 10000, default 50)
        
    Returns:
        List of similar companies with full company data including:
        - domain, name, description
        - industry, size, revenue
        - location, social links
        - technologies used
        - relevance score (A, B, C)
        
    Example:
        {
            "total": 1523,
            "companies": [
                {
                    "company": {
                        "domain": "similar-company.com",
                        "name": "Similar Company",
                        "companySize": "51-200",
                        "industries": ["SaaS", "B2B"]
                    },
                    "relevance": "A"
                }
            ]
        }
    """
    client = get_ocean_client()
    
    # Build request body
    data: dict[str, Any] = {"size": min(limit, 10000)}
    
    companies_filters: dict[str, Any] = {}
    
    if similar_to_domains:
        companies_filters["similarToDomains"] = similar_to_domains
    
    if industries:
        companies_filters["industries"] = industries
    
    if company_sizes:
        companies_filters["companySizes"] = company_sizes
    
    if countries:
        companies_filters["countries"] = countries
    
    if technologies:
        companies_filters["technologies"] = technologies
    
    if companies_filters:
        data["companiesFilters"] = companies_filters
    
    return client.post("/v3/search/companies", data)


@tool("Search Lookalike People")
def search_lookalike_people(
    job_titles: list[str] | None = None,
    seniorities: list[str] | None = None,
    departments: list[str] | None = None,
    similar_to_domains: list[str] | None = None,
    company_sizes: list[str] | None = None,
    countries: list[str] | None = None,
    people_per_company: int | None = None,
    limit: int = 50,
) -> dict[str, Any]:
    """
    Find people matching specific criteria at target companies.
    
    Use this to find decision-makers and contacts at companies
    matching your ideal customer profile.
    
    Args:
        job_titles: Filter by job titles (e.g., ["CEO", "VP Marketing", "CTO"])
        seniorities: Filter by seniority (e.g., ["C-Level", "VP", "Director", "Manager"])
        departments: Filter by department (e.g., ["Sales", "Marketing", "Engineering"])
        similar_to_domains: Find people at companies similar to these domains
        company_sizes: Filter by company size (e.g., ["11-50", "51-200"])
        countries: Filter by country codes (e.g., ["us", "uk"])
        people_per_company: Max people to return per company (optional)
        limit: Total number of people to return (max 10000, default 50)
        
    Returns:
        List of people with full profile data including:
        - name, title, department, seniority
        - LinkedIn URL, location
        - email and phone (if available)
        - company information
        
    Example:
        {
            "total": 892,
            "people": [
                {
                    "id": "abc123",
                    "name": "John Doe",
                    "jobTitle": "VP Sales",
                    "seniorities": ["VP"],
                    "departments": ["Sales"],
                    "linkedinUrl": "https://linkedin.com/in/johndoe",
                    "company": {
                        "name": "Target Company",
                        "companySize": "51-200"
                    }
                }
            ]
        }
    """
    client = get_ocean_client()
    
    # Build request body
    data: dict[str, Any] = {"size": min(limit, 10000)}
    
    if people_per_company:
        data["peoplePerCompany"] = people_per_company
    
    people_filters: dict[str, Any] = {}
    companies_filters: dict[str, Any] = {}
    
    # People filters
    if job_titles:
        people_filters["jobTitles"] = job_titles
    
    if seniorities:
        people_filters["seniorities"] = seniorities
    
    if departments:
        people_filters["departments"] = departments
    
    if countries:
        people_filters["countries"] = countries
    
    # Company filters
    if similar_to_domains:
        companies_filters["similarToDomains"] = similar_to_domains
    
    if company_sizes:
        companies_filters["companySizes"] = company_sizes
    
    if people_filters:
        data["peopleFilters"] = people_filters
    
    if companies_filters:
        data["companiesFilters"] = companies_filters
    
    return client.post("/v3/search/people", data)


@tool("Enrich Company from Ocean.io")
def enrich_company(domain: str) -> dict[str, Any]:
    """
    Get detailed company information from Ocean.io database.
    
    Args:
        domain: Company domain to look up (e.g., "company.com")
        
    Returns:
        Full company profile including:
        - Name, description, legal name
        - Industry, size, revenue
        - Locations, social media
        - Technologies used
        - Department sizes
        - Funding information
        - Headcount growth
        
    Example:
        {
            "domain": "acme.com",
            "name": "Acme Inc",
            "companySize": "51-200",
            "industries": ["SaaS", "B2B"],
            "revenue": "10-50M",
            "technologies": ["HubSpot", "Salesforce"]
        }
    """
    client = get_ocean_client()
    return client.post("/v2/enrich/companies", {"domains": [domain]})


@tool("Expand Company List")
def expand_company_list(
    seed_domains: list[str],
    expansion_factor: int = 10,
    company_sizes: list[str] | None = None,
    countries: list[str] | None = None,
) -> dict[str, Any]:
    """
    Expand a list of seed companies by finding lookalikes.
    
    This is a convenience tool that takes your existing target companies
    and finds similar ones to multiply your list size.
    
    Args:
        seed_domains: Your existing target company domains (e.g., ["stripe.com", "square.com"])
        expansion_factor: How many lookalikes per seed company (default 10)
        company_sizes: Optional filter by company size
        countries: Optional filter by countries
        
    Returns:
        Expanded list of companies similar to your seeds.
        
    Example:
        Input: ["stripe.com"] with expansion_factor=10
        Output: 10 companies similar to Stripe
    """
    client = get_ocean_client()
    
    data: dict[str, Any] = {
        "size": len(seed_domains) * expansion_factor,
        "companiesFilters": {
            "similarToDomains": seed_domains,
        }
    }
    
    if company_sizes:
        data["companiesFilters"]["companySizes"] = company_sizes
    
    if countries:
        data["companiesFilters"]["countries"] = countries
    
    return client.post("/v3/search/companies", data)


@tool("Find Decision Makers")
def find_decision_makers(
    domains: list[str],
    titles: list[str] | None = None,
    departments: list[str] | None = None,
    seniorities: list[str] | None = None,
    people_per_company: int = 3,
) -> dict[str, Any]:
    """
    Find key decision makers at specific companies.
    
    Use this after finding lookalike companies to identify
    the right people to contact at each company.
    
    Args:
        domains: Company domains to find people at
        titles: Job titles to look for (default: C-level and VP titles)
        departments: Departments to target
        seniorities: Seniority levels (default: ["C-Level", "VP", "Director"])
        people_per_company: Max people per company (default 3)
        
    Returns:
        List of decision makers at the target companies.
        
    Example:
        Input: domains=["acme.com"], departments=["Sales"]
        Output: Sales leaders at Acme
    """
    client = get_ocean_client()
    
    # Default to executive-level if not specified
    if not seniorities and not titles:
        seniorities = ["C-Level", "VP", "Director"]
    
    data: dict[str, Any] = {
        "size": len(domains) * people_per_company * 2,  # Buffer for filtering
        "peoplePerCompany": people_per_company,
        "companiesFilters": {
            "includeDomains": domains,
        },
        "peopleFilters": {}
    }
    
    if titles:
        data["peopleFilters"]["jobTitles"] = titles
    
    if departments:
        data["peopleFilters"]["departments"] = departments
    
    if seniorities:
        data["peopleFilters"]["seniorities"] = seniorities
    
    return client.post("/v3/search/people", data)


@tool("Get Ocean.io Credit Balance")
def get_credit_balance() -> dict[str, Any]:
    """
    Check available credits for the Ocean.io account.
    
    Returns:
        Credit balance information including:
        - Standard credits
        - Email credits
        - Phone credits
        
    Example:
        {
            "standardCredits": 5000,
            "emailCredits": 1000,
            "phoneCredits": 500
        }
    """
    client = get_ocean_client()
    return client.get("/credit-balance")


# Export all tools as a list for easy agent assignment
ocean_tools = [
    search_lookalike_companies,
    search_lookalike_people,
    enrich_company,
    expand_company_list,
    find_decision_makers,
    get_credit_balance,
]

