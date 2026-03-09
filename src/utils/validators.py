"""Input validation utilities"""
from typing import List, Optional
import re


def validate_email(email: str) -> bool:
    """
    Validate email address format
    
    Args:
        email: Email address to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not email:
        return False
    
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_url(url: str) -> bool:
    """
    Validate URL format
    
    Args:
        url: URL to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not url:
        return False
    
    pattern = r'^https?://[^\s/$.?#].[^\s]*$'
    return bool(re.match(pattern, url, re.I))


def validate_job_sites(sites: List[str], allowed_sites: List[str]) -> tuple:
    """
    Validate job site names
    
    Args:
        sites: List of site names to validate
        allowed_sites: List of allowed site names
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not sites:
        return False, "At least one job site must be specified"
    
    invalid_sites = [site for site in sites if site not in allowed_sites]
    
    if invalid_sites:
        return False, f"Invalid job sites: {', '.join(invalid_sites)}. Allowed: {', '.join(allowed_sites)}"
    
    return True, None
