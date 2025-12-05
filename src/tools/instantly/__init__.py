"""
Instantly API v2 tools for campaign management.

Available tools:
- list_campaigns: Get all campaigns
- get_campaign: Get campaign details
- create_campaign: Set up new campaign
- add_leads_to_campaign: Import leads to campaign
- list_leads: List leads in campaign
- get_campaign_analytics: Performance metrics
- list_accounts: List email accounts
"""

from src.tools.instantly.tools import (
    list_campaigns,
    get_campaign,
    create_campaign,
    add_leads_to_campaign,
    list_leads,
    get_campaign_analytics,
    list_accounts,
    instantly_tools,
)

__all__ = [
    "list_campaigns",
    "get_campaign",
    "create_campaign",
    "add_leads_to_campaign",
    "list_leads",
    "get_campaign_analytics",
    "list_accounts",
    "instantly_tools",
]

