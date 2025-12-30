"""
Tool definitions for the Cold Outbound Dream Team.

This module contains all API integration tools:
- LeadMagic tools: Email finding, validation, profile enrichment
- Instantly tools: Campaign management, lead import
- Firecrawl tools: Web scraping, content extraction
- Ocean tools: Lookalike company/people discovery
- HeyReach tools: LinkedIn campaign management, messaging
- Octave tools: Lead qualification, prospecting, content generation
"""

from src.tools.leadmagic import leadmagic_tools
from src.tools.instantly import instantly_tools
from src.tools.firecrawl import firecrawl_tools
from src.tools.ocean import ocean_tools
from src.tools.heyreach import heyreach_tools
from src.tools.octave import octave_tools

__all__ = [
    "leadmagic_tools",
    "instantly_tools",
    "firecrawl_tools",
    "ocean_tools",
    "heyreach_tools",
    "octave_tools",
]

