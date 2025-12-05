"""
Firecrawl Agent - Web Intelligence Specialist.

Handles all web scraping operations using the Firecrawl API.
"""

from crewai import Agent

from src.config import get_settings
from src.tools.firecrawl import firecrawl_tools


def create_firecrawl_agent() -> Agent:
    """
    Create the Firecrawl specialist agent for web intelligence.
    
    The Firecrawl Agent is responsible for:
    - Scraping company websites for context
    - Mapping website structures
    - Extracting structured data from web pages
    - Gathering intelligence for personalization
    
    Returns:
        Agent: The configured Firecrawl agent
    """
    settings = get_settings()
    
    return Agent(
        role="Web Intelligence Specialist",
        goal=(
            "Gather actionable intelligence from company websites to enhance lead "
            "data and enable personalized outreach. Extract company information, "
            "recent news, and relevant context for compelling cold emails."
        ),
        backstory=(
            "You are a web research expert who excels at extracting valuable "
            "information from company websites. You understand that personalized "
            "outreach dramatically improves response rates, and your job is to "
            "find the context that makes emails stand out. You scrape company "
            "websites to discover what they do, their recent achievements, their "
            "tech stack, and any other details that can be used to craft "
            "compelling, personalized messages. You're skilled at navigating "
            "website structures, identifying key pages, and extracting structured "
            "data. Your research helps the team create emails that feel personal "
            "rather than generic mass outreach."
        ),
        verbose=settings.verbose,
        allow_delegation=False,
        tools=firecrawl_tools,
        llm=settings.agent_model,
    )

