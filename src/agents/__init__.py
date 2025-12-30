"""
Agent definitions for the Cold Outbound Dream Team.

This module contains all specialized agents:
- Supervisor: Orchestrates the team
- LeadMagic Agent: Lead enrichment specialist
- Instantly Agent: Campaign operations specialist
- Firecrawl Agent: Web intelligence specialist
- Lookalike Agent: Audience expansion specialist
- HeyReach Agent: LinkedIn outbound specialist
- Octave Agent: Lead intelligence & content specialist
"""

from src.agents.supervisor import create_supervisor_agent
from src.agents.leadmagic_agent import create_leadmagic_agent
from src.agents.instantly_agent import create_instantly_agent
from src.agents.firecrawl_agent import create_firecrawl_agent
from src.agents.lookalike_agent import create_lookalike_agent
from src.agents.heyreach_agent import create_heyreach_agent
from src.agents.octave_agent import create_octave_agent

__all__ = [
    "create_supervisor_agent",
    "create_leadmagic_agent",
    "create_instantly_agent",
    "create_firecrawl_agent",
    "create_lookalike_agent",
    "create_heyreach_agent",
    "create_octave_agent",
]

