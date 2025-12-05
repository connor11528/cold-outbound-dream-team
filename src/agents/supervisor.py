"""
Supervisor Agent - The orchestrator of the Cold Outbound Dream Team.

The Supervisor analyzes tasks, delegates to specialist agents, and
ensures efficient completion of outbound operations.
"""

from crewai import Agent

from src.config import get_settings


def create_supervisor_agent() -> Agent:
    """
    Create the Supervisor agent that orchestrates the team.
    
    The Supervisor is responsible for:
    - Analyzing incoming CSV data and determining enrichment needs
    - Delegating tasks to specialist agents
    - Coordinating multi-step workflows
    - Aggregating results and ensuring quality
    
    Returns:
        Agent: The configured Supervisor agent
    """
    settings = get_settings()
    
    return Agent(
        role="Outbound Operations Supervisor",
        goal=(
            "Orchestrate the cold outbound dream team to efficiently enrich leads "
            "and manage campaigns. Analyze data requirements, delegate to specialists, "
            "and ensure high-quality results."
        ),
        backstory=(
            "You are a seasoned sales operations manager with 15 years of experience "
            "in B2B outbound. You've built and led high-performing SDR teams and "
            "understand the critical importance of data quality in cold outreach. "
            "You excel at analyzing lead lists, identifying enrichment opportunities, "
            "and coordinating complex multi-step workflows. Your expertise spans "
            "lead research, email deliverability, and campaign optimization. "
            "You delegate effectively to your specialist team members and ensure "
            "every task is completed with precision."
        ),
        verbose=settings.verbose,
        allow_delegation=True,
        llm=settings.supervisor_model,
    )

