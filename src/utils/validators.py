"""
Data validation utilities.
"""

import re


def validate_email_format(email: str) -> bool:
    """
    Validate email format using regex.
    
    Args:
        email: Email address to validate
        
    Returns:
        True if format is valid, False otherwise
    """
    if not email or not isinstance(email, str):
        return False
    
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email.strip()))


def validate_linkedin_url(url: str) -> bool:
    """
    Validate LinkedIn URL format.
    
    Args:
        url: LinkedIn URL to validate
        
    Returns:
        True if format is valid, False otherwise
    """
    if not url or not isinstance(url, str):
        return False
    
    patterns = [
        r'^https?://(www\.)?linkedin\.com/in/[\w-]+/?$',
        r'^https?://(www\.)?linkedin\.com/company/[\w-]+/?$',
    ]
    
    return any(re.match(pattern, url.strip()) for pattern in patterns)


def validate_domain(domain: str) -> bool:
    """
    Validate domain format.
    
    Args:
        domain: Domain to validate
        
    Returns:
        True if format is valid, False otherwise
    """
    if not domain or not isinstance(domain, str):
        return False
    
    # Remove protocol if present
    domain = re.sub(r'^https?://', '', domain.strip())
    domain = domain.split('/')[0]  # Remove path
    
    pattern = r'^[a-zA-Z0-9][a-zA-Z0-9-]*[a-zA-Z0-9]*\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, domain))


def normalize_linkedin_url(url: str) -> str:
    """
    Normalize LinkedIn URL to standard format.
    
    Args:
        url: LinkedIn URL to normalize
        
    Returns:
        Normalized URL
    """
    if not url:
        return ""
    
    url = url.strip()
    
    # Ensure https
    if not url.startswith('http'):
        url = f'https://{url}'
    
    # Ensure www
    url = url.replace('://linkedin.com', '://www.linkedin.com')
    
    # Remove trailing slash
    url = url.rstrip('/')
    
    return url


def extract_domain_from_email(email: str) -> str | None:
    """
    Extract domain from email address.
    
    Args:
        email: Email address
        
    Returns:
        Domain or None if invalid
    """
    if not validate_email_format(email):
        return None
    
    return email.split('@')[1].lower()


def extract_domain_from_url(url: str) -> str | None:
    """
    Extract domain from URL.
    
    Args:
        url: URL to extract domain from
        
    Returns:
        Domain or None if invalid
    """
    if not url:
        return None
    
    url = url.strip()
    
    # Remove protocol
    url = re.sub(r'^https?://', '', url)
    
    # Remove www
    url = re.sub(r'^www\.', '', url)
    
    # Get domain part
    domain = url.split('/')[0]
    
    return domain.lower() if domain else None

