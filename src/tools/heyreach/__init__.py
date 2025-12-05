"""
HeyReach API tools for LinkedIn outbound campaigns.

Available tools:
- list_linkedin_campaigns: Get all LinkedIn campaigns
- get_campaign: Get campaign details
- add_leads_to_campaign: Add leads to LinkedIn campaign
- get_leads_from_campaign: Get leads in a campaign
- pause_campaign: Pause a campaign
- resume_campaign: Resume a campaign
- list_linkedin_accounts: Get connected LinkedIn accounts
- create_lead_list: Create a new lead list
- add_leads_to_list: Add leads to a list
- send_linkedin_message: Send a message in LinkedIn
- get_conversations: Get LinkedIn conversations
"""

from src.tools.heyreach.tools import (
    check_api_key,
    list_linkedin_campaigns,
    get_campaign,
    add_leads_to_campaign,
    get_leads_from_campaign,
    pause_campaign,
    resume_campaign,
    list_linkedin_accounts,
    create_lead_list,
    add_leads_to_list,
    send_linkedin_message,
    get_conversations,
    get_campaign_stats,
    heyreach_tools,
)

__all__ = [
    "check_api_key",
    "list_linkedin_campaigns",
    "get_campaign",
    "add_leads_to_campaign",
    "get_leads_from_campaign",
    "pause_campaign",
    "resume_campaign",
    "list_linkedin_accounts",
    "create_lead_list",
    "add_leads_to_list",
    "send_linkedin_message",
    "get_conversations",
    "get_campaign_stats",
    "heyreach_tools",
]

