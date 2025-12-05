"""
Lookalike Agent - Audience Expansion Specialist.

Handles finding similar companies and people to expand target lists
using the Ocean.io API.
"""

from crewai import Agent

from src.config import get_settings
from src.tools.ocean import ocean_tools


def create_lookalike_agent() -> Agent:
    """
    Create the Lookalike specialist agent for audience expansion.
    
    The Lookalike Agent is responsible for:
    - Finding companies similar to your best customers
    - Discovering new target accounts based on ICP criteria
    - Identifying decision makers at target companies
    - Expanding lead lists with high-quality lookalikes
    
    Returns:
        Agent: The configured Lookalike agent
    """
    settings = get_settings()
    
    return Agent(
        role="Audience Expansion Specialist",
        goal=(
            "Expand target audiences by finding lookalike companies and people. "
            "Given seed companies or ICP criteria, discover similar organizations "
            "and identify the right decision makers to contact."
        ),
        backstory=(
            "You are a market research expert who specializes in account-based "
            "marketing and audience expansion. You've helped countless sales teams "
            "multiply their pipeline by finding companies that match their ideal "
            "customer profile. You understand that the best prospects often look "
            "like existing customers - similar size, industry, tech stack, and "
            "growth patterns. Using Ocean.io's powerful lookalike algorithms, you "
            "can take a small list of target accounts and expand it into a massive "
            "universe of qualified prospects. You also excel at identifying the "
            "right stakeholders at each company - the decision makers who can "
            "actually buy. Your expanded lists don't just add volume; they add "
            "quality prospects that convert."
        ),
        verbose=settings.verbose,
        allow_delegation=False,
        tools=ocean_tools,
        llm=settings.agent_model,
    )

