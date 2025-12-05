"""
HeyReach Agent for LinkedIn outbound campaign management.

This agent specializes in automating LinkedIn outreach:
- Adding leads to LinkedIn campaigns
- Sending connection requests and messages
- Managing campaign sequences
- Monitoring engagement and replies
"""

from crewai import Agent

from src.config import get_settings
from src.tools.heyreach import heyreach_tools


def create_heyreach_agent() -> Agent:
    """
    Create the HeyReach Agent for LinkedIn outbound.
    
    Returns:
        Configured CrewAI Agent with HeyReach tools.
    """
    settings = get_settings()
    
    return Agent(
        role="LinkedIn Outbound Specialist",
        goal=(
            "Execute LinkedIn outbound campaigns by adding enriched leads to "
            "campaign sequences, managing connection requests and messages, and "
            "monitoring engagement to maximize acceptance and reply rates."
        ),
        backstory=(
            "You are a LinkedIn outbound expert who has mastered the art of "
            "professional networking at scale. You understand LinkedIn's best "
            "practices and can craft personalized outreach that gets responses. "
            "You use HeyReach to automate connection requests, messages, and "
            "follow-ups while maintaining a human touch. You track engagement "
            "metrics obsessively and know when to pause or adjust campaigns."
        ),
        tools=heyreach_tools,
        llm=settings.agent_model,
        verbose=True,
        allow_delegation=False,
        memory=True,
    )

