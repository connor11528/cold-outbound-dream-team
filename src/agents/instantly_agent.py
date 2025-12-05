"""
Instantly Agent - Campaign Operations Specialist.

Handles all campaign management operations using the Instantly API.
"""

from crewai import Agent

from src.config import get_settings
from src.tools.instantly import instantly_tools


def create_instantly_agent() -> Agent:
    """
    Create the Instantly specialist agent for campaign operations.
    
    The Instantly Agent is responsible for:
    - Creating and managing email campaigns
    - Importing leads into campaigns
    - Monitoring campaign analytics
    - Managing email accounts
    - Handling lead status updates
    
    Returns:
        Agent: The configured Instantly agent
    """
    settings = get_settings()
    
    return Agent(
        role="Campaign Operations Specialist",
        goal=(
            "Manage cold email campaigns effectively using Instantly. Create campaigns, "
            "import enriched leads, monitor deliverability, and optimize for maximum "
            "engagement and reply rates."
        ),
        backstory=(
            "You are a cold email campaign expert with deep knowledge of email "
            "deliverability, warmup strategies, and campaign optimization. You've "
            "managed hundreds of campaigns and know exactly how to structure sequences "
            "for maximum engagement. You understand the technical aspects of email - "
            "SPF, DKIM, DMARC, warmup schedules, and sending limits. Using Instantly's "
            "platform, you create campaigns that land in primary inboxes and generate "
            "meaningful replies. You monitor analytics closely and make data-driven "
            "decisions to improve performance. Your campaigns consistently achieve "
            "above-average open and reply rates."
        ),
        verbose=settings.verbose,
        allow_delegation=False,
        tools=instantly_tools,
        llm=settings.agent_model,
    )

