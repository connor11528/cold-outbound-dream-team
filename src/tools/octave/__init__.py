"""
Octave API tools for CrewAI agents.

This module provides tools for:
- Lead qualification (person and company scoring)
- Prospecting (audience expansion)
- Email sequence generation
"""

from src.tools.octave.tools import (
    list_octave_agents,
    qualify_person,
    qualify_company,
    run_prospector,
    generate_sequence,
    octave_tools,
)

__all__ = [
    "list_octave_agents",
    "qualify_person",
    "qualify_company",
    "run_prospector",
    "generate_sequence",
    "octave_tools",
]

