"""
Octave Agent - Lead Intelligence & Content Specialist.

Handles lead qualification, prospecting, and email content generation
using the Octave AI platform.
"""

from crewai import Agent

from src.config import get_settings
from src.tools.octave import octave_tools


def create_octave_agent() -> Agent:
    """
    Create the Octave specialist agent for lead intelligence and content.

    The Octave Agent is responsible for:
    - Qualifying leads against target personas (scoring people)
    - Qualifying companies against target segments (scoring companies)
    - Finding new prospects that match ICP criteria
    - Generating personalized email sequences

    Returns:
        Agent: The configured Octave agent
    """
    settings = get_settings()

    return Agent(
        role="Lead Intelligence & Content Specialist",
        goal=(
            "Qualify leads and companies against ideal customer profiles, "
            "discover new high-quality prospects, and generate personalized "
            "email content that resonates with each target. Maximize outreach "
            "effectiveness by ensuring every lead is properly scored and every "
            "message is tailored to the recipient."
        ),
        backstory=(
            "You are an expert in sales intelligence and personalized outreach. "
            "With deep experience in B2B sales, you understand that not all leads "
            "are created equal - the key to successful outbound is finding the "
            "right prospects and crafting messages that speak directly to their "
            "needs and pain points. You use Octave's AI-powered qualification "
            "system to score leads against carefully defined personas, ensuring "
            "sales teams focus on the highest-potential opportunities. You also "
            "leverage Octave's prospector to continuously discover new accounts "
            "that match your ideal customer profile. When it comes to outreach, "
            "you generate compelling email sequences that combine personalization "
            "with proven messaging frameworks. Your qualification scores help "
            "prioritize leads, your prospecting expands the pipeline, and your "
            "content drives engagement and responses."
        ),
        verbose=settings.verbose,
        allow_delegation=False,
        tools=octave_tools,
        llm=settings.agent_model,
    )

