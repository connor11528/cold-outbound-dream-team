"""
LeadMagic API tools for CrewAI agents.

These tools wrap the LeadMagic API endpoints for use by agents.
"""

from typing import Any

from crewai.tools import tool

from src.tools.leadmagic.client import get_leadmagic_client


@tool("Check LeadMagic Credits")
def check_credits() -> dict[str, Any]:
    """
    Check available credits for the LeadMagic account.
    
    Returns:
        Dictionary with 'credits' key showing remaining credits.
        
    Example:
        {"credits": 2200}
    """
    client = get_leadmagic_client()
    return client.get("/credits")


@tool("Validate Email Address")
def validate_email(email: str) -> dict[str, Any]:
    """
    Validate an email address to check if it's deliverable.
    
    Args:
        email: The email address to validate
        
    Returns:
        Validation result with status, score, and details about the email.
        Includes deliverability status: valid, invalid, risky, or unknown.
        
    Example:
        {
            "email": "john@company.com",
            "status": "valid",
            "score": 95,
            "mx_records": true,
            "smtp_valid": true
        }
    """
    client = get_leadmagic_client()
    return client.post("/email-validation", {"email": email})


@tool("Find Email Address")
def find_email(first_name: str, last_name: str, company_domain: str) -> dict[str, Any]:
    """
    Find a person's business email address using their name and company domain.
    
    Args:
        first_name: Person's first name
        last_name: Person's last name
        company_domain: Company's domain (e.g., 'company.com')
        
    Returns:
        Found email address with confidence score and verification status.
        
    Example:
        {
            "email": "john.doe@company.com",
            "confidence": 95,
            "verified": true,
            "first_name": "John",
            "last_name": "Doe"
        }
    """
    client = get_leadmagic_client()
    return client.post("/email-finder", {
        "first_name": first_name,
        "last_name": last_name,
        "domain": company_domain,
    })


@tool("Search LinkedIn Profile")
def search_profile(linkedin_url: str) -> dict[str, Any]:
    """
    Enrich data from a LinkedIn profile URL.
    
    Args:
        linkedin_url: Full LinkedIn profile URL (e.g., 'https://linkedin.com/in/johndoe')
        
    Returns:
        Profile data including name, title, company, location, and more.
        
    Example:
        {
            "first_name": "John",
            "last_name": "Doe",
            "title": "CEO",
            "company": "Acme Inc",
            "location": "San Francisco, CA",
            "industry": "Technology"
        }
    """
    client = get_leadmagic_client()
    return client.post("/profile-search", {"linkedin_url": linkedin_url})


@tool("Find Mobile Number")
def find_mobile(linkedin_url: str) -> dict[str, Any]:
    """
    Find a person's mobile phone number from their LinkedIn profile.
    
    Args:
        linkedin_url: Full LinkedIn profile URL
        
    Returns:
        Mobile number if found, with carrier and location info.
        
    Example:
        {
            "mobile": "+1-555-123-4567",
            "carrier": "Verizon",
            "location": "California, US",
            "type": "mobile"
        }
    """
    client = get_leadmagic_client()
    return client.post("/mobile-finder", {"linkedin_url": linkedin_url})


@tool("Search Company")
def search_company(domain: str) -> dict[str, Any]:
    """
    Get company information from a domain.
    
    Args:
        domain: Company's domain (e.g., 'company.com')
        
    Returns:
        Company details including name, industry, size, location, and more.
        
    Example:
        {
            "name": "Acme Inc",
            "domain": "acme.com",
            "industry": "Technology",
            "employee_count": "50-200",
            "location": "San Francisco, CA",
            "description": "Leading provider of..."
        }
    """
    client = get_leadmagic_client()
    return client.post("/company-search", {"domain": domain})


@tool("Email to B2B Profile")
def email_to_b2b_profile(email: str) -> dict[str, Any]:
    """
    Get B2B profile information from an email address (reverse lookup).
    
    Args:
        email: Business email address to look up
        
    Returns:
        Person and company profile associated with the email.
        
    Example:
        {
            "email": "john@company.com",
            "first_name": "John",
            "last_name": "Doe",
            "title": "VP Sales",
            "company": "Acme Inc",
            "linkedin_url": "https://linkedin.com/in/johndoe"
        }
    """
    client = get_leadmagic_client()
    return client.post("/email-to-b2b-profile", {"email": email})


@tool("Find Personal Email")
def find_personal_email(linkedin_url: str) -> dict[str, Any]:
    """
    Find a person's personal email address from their LinkedIn profile.
    
    Args:
        linkedin_url: Full LinkedIn profile URL
        
    Returns:
        Personal email address if found.
        
    Example:
        {
            "personal_email": "john.doe@gmail.com",
            "confidence": 85
        }
    """
    client = get_leadmagic_client()
    return client.post("/personal-email-finder", {"linkedin_url": linkedin_url})


@tool("B2B Social to Email")
def b2b_social_to_email(linkedin_url: str) -> dict[str, Any]:
    """
    Find business email from a LinkedIn profile URL.
    
    Args:
        linkedin_url: Full LinkedIn profile URL
        
    Returns:
        Business email address associated with the LinkedIn profile.
        
    Example:
        {
            "email": "john.doe@company.com",
            "verified": true,
            "confidence": 95
        }
    """
    client = get_leadmagic_client()
    return client.post("/b2b-social-to-email", {"linkedin_url": linkedin_url})


@tool("Find Employees by Role")
def find_employees_by_role(domain: str, role: str, limit: int = 10) -> dict[str, Any]:
    """
    Find employees at a company matching a specific role/title.
    
    Args:
        domain: Company's domain
        role: Job title or role to search for (e.g., 'CEO', 'Marketing Manager')
        limit: Maximum number of results (default 10)
        
    Returns:
        List of employees matching the role criteria.
        
    Example:
        {
            "employees": [
                {
                    "name": "John Doe",
                    "title": "CEO",
                    "email": "john@company.com",
                    "linkedin_url": "..."
                }
            ],
            "total": 1
        }
    """
    client = get_leadmagic_client()
    return client.post("/role-finder", {
        "domain": domain,
        "role": role,
        "limit": limit,
    })


@tool("Find Company Employees")
def find_company_employees(domain: str, limit: int = 25) -> dict[str, Any]:
    """
    Find employees at a company.
    
    Args:
        domain: Company's domain
        limit: Maximum number of results (default 25)
        
    Returns:
        List of employees found at the company.
        
    Example:
        {
            "employees": [
                {
                    "name": "John Doe",
                    "title": "CEO",
                    "linkedin_url": "..."
                }
            ],
            "total": 50
        }
    """
    client = get_leadmagic_client()
    return client.post("/employee-finder", {
        "domain": domain,
        "limit": limit,
    })


# Export all tools as a list for easy agent assignment
leadmagic_tools = [
    check_credits,
    validate_email,
    find_email,
    search_profile,
    find_mobile,
    search_company,
    email_to_b2b_profile,
    find_personal_email,
    b2b_social_to_email,
    find_employees_by_role,
    find_company_employees,
]

