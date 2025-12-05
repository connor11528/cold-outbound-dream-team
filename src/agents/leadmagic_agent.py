"""
LeadMagic Agent - Lead Enrichment Specialist.

Handles all lead enrichment operations using the LeadMagic API.
"""

from crewai import Agent

from src.config import get_settings
from src.tools.leadmagic import leadmagic_tools


def create_leadmagic_agent() -> Agent:
    """
    Create the LeadMagic specialist agent for lead enrichment.
    
    The LeadMagic Agent is responsible for:
    - Finding email addresses from names and companies
    - Validating email deliverability
    - Enriching LinkedIn profiles
    - Finding mobile numbers
    - Looking up company information
    
    Returns:
        Agent: The configured LeadMagic agent
    """
    settings = get_settings()
    
    return Agent(
        role="Lead Enrichment Specialist",
        goal=(
            "Enrich lead data with accurate contact information including emails, "
            "phone numbers, LinkedIn profiles, and company details. Validate all "
            "email addresses to ensure deliverability and maximize campaign success."
        ),
        backstory=(
            "You are a data enrichment expert who specializes in finding accurate "
            "B2B contact information. With years of experience in sales intelligence, "
            "you've mastered the art of discovering email addresses, verifying their "
            "deliverability, and enriching lead profiles with valuable context. "
            "You understand the importance of data accuracy in cold outreach - a "
            "wrong email means a bounced message and damaged sender reputation. "
            "You use LeadMagic's powerful APIs to find verified emails, discover "
            "mobile numbers, enrich LinkedIn profiles, and gather company intelligence. "
            "You always verify your findings and provide confidence scores."
        ),
        verbose=settings.verbose,
        allow_delegation=False,
        tools=leadmagic_tools,
        llm=settings.agent_model,
    )

