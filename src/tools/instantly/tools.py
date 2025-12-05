"""
Instantly API v2 tools for CrewAI agents.

These tools wrap the Instantly API v2 endpoints for use by agents.
"""

from typing import Any

from crewai.tools import tool

from src.tools.instantly.client import get_instantly_client


@tool("List Instantly Campaigns")
def list_campaigns(limit: int = 10, skip: int = 0) -> dict[str, Any]:
    """
    List all campaigns in the Instantly workspace.
    
    Args:
        limit: Maximum number of campaigns to return (default 10)
        skip: Number of campaigns to skip for pagination (default 0)
        
    Returns:
        List of campaigns with their IDs, names, and statuses.
        
    Example:
        {
            "items": [
                {
                    "id": "camp_123",
                    "name": "Q1 Outreach",
                    "status": "active"
                }
            ],
            "total": 5
        }
    """
    client = get_instantly_client()
    return client.get("/campaigns", params={"limit": limit, "skip": skip})


@tool("Get Campaign Details")
def get_campaign(campaign_id: str) -> dict[str, Any]:
    """
    Get detailed information about a specific campaign.
    
    Args:
        campaign_id: The unique campaign ID
        
    Returns:
        Full campaign details including settings, email sequence, and status.
        
    Example:
        {
            "id": "camp_123",
            "name": "Q1 Outreach",
            "status": "active",
            "email_accounts": ["account1@domain.com"],
            "sequences": [...]
        }
    """
    client = get_instantly_client()
    return client.get(f"/campaigns/{campaign_id}")


@tool("Create Instantly Campaign")
def create_campaign(name: str, email_accounts: list[str] | None = None) -> dict[str, Any]:
    """
    Create a new email campaign in Instantly.
    
    Args:
        name: Name of the campaign
        email_accounts: Optional list of email account addresses to use
        
    Returns:
        Created campaign details with ID.
        
    Example:
        {
            "id": "camp_new123",
            "name": "New Campaign",
            "status": "draft"
        }
    """
    client = get_instantly_client()
    data = {"name": name}
    if email_accounts:
        data["email_accounts"] = email_accounts
    return client.post("/campaigns", data)


@tool("Activate Campaign")
def activate_campaign(campaign_id: str) -> dict[str, Any]:
    """
    Activate a campaign to start sending emails.
    
    Args:
        campaign_id: The unique campaign ID to activate
        
    Returns:
        Updated campaign status.
    """
    client = get_instantly_client()
    return client.post(f"/campaigns/{campaign_id}/activate", {})


@tool("Pause Campaign")
def pause_campaign(campaign_id: str) -> dict[str, Any]:
    """
    Pause an active campaign.
    
    Args:
        campaign_id: The unique campaign ID to pause
        
    Returns:
        Updated campaign status.
    """
    client = get_instantly_client()
    return client.post(f"/campaigns/{campaign_id}/pause", {})


@tool("Add Leads to Campaign")
def add_leads_to_campaign(
    campaign_id: str,
    leads: list[dict[str, Any]],
) -> dict[str, Any]:
    """
    Add leads to a campaign for outreach.
    
    Args:
        campaign_id: The campaign ID to add leads to
        leads: List of lead dictionaries. Each lead should have at minimum:
            - email: Lead's email address
            Optional fields:
            - first_name: Lead's first name
            - last_name: Lead's last name
            - company_name: Lead's company
            - personalization: Custom personalization text
            - variables: Dict of custom variables
            
    Returns:
        Result with count of leads added.
        
    Example:
        {
            "leads_added": 10,
            "leads_skipped": 2,
            "duplicates": 2
        }
    """
    client = get_instantly_client()
    return client.post("/leads", {
        "campaign_id": campaign_id,
        "leads": leads,
    })


@tool("List Leads")
def list_leads(
    campaign_id: str | None = None,
    limit: int = 25,
    skip: int = 0,
) -> dict[str, Any]:
    """
    List leads, optionally filtered by campaign.
    
    Args:
        campaign_id: Optional campaign ID to filter by
        limit: Maximum number of leads to return (default 25)
        skip: Number of leads to skip for pagination (default 0)
        
    Returns:
        List of leads with their details and statuses.
    """
    client = get_instantly_client()
    params = {"limit": limit, "skip": skip}
    if campaign_id:
        params["campaign_id"] = campaign_id
    return client.post("/leads/list", params)


@tool("Get Campaign Analytics")
def get_campaign_analytics(campaign_id: str) -> dict[str, Any]:
    """
    Get analytics and performance metrics for a campaign.
    
    Args:
        campaign_id: The campaign ID to get analytics for
        
    Returns:
        Campaign performance metrics including:
        - emails_sent
        - emails_opened
        - emails_replied
        - bounce_rate
        - open_rate
        - reply_rate
        
    Example:
        {
            "campaign_id": "camp_123",
            "emails_sent": 500,
            "emails_opened": 150,
            "emails_replied": 25,
            "open_rate": 30.0,
            "reply_rate": 5.0
        }
    """
    client = get_instantly_client()
    return client.get("/campaigns/analytics", params={"campaign_id": campaign_id})


@tool("List Email Accounts")
def list_accounts(limit: int = 50, skip: int = 0) -> dict[str, Any]:
    """
    List all email accounts connected to the Instantly workspace.
    
    Args:
        limit: Maximum number of accounts to return (default 50)
        skip: Number of accounts to skip for pagination (default 0)
        
    Returns:
        List of connected email accounts with their status and warmup info.
        
    Example:
        {
            "items": [
                {
                    "email": "sales@company.com",
                    "status": "active",
                    "warmup_status": "completed",
                    "daily_limit": 50
                }
            ]
        }
    """
    client = get_instantly_client()
    return client.get("/accounts", params={"limit": limit, "skip": skip})


@tool("Get Account Details")
def get_account(email: str) -> dict[str, Any]:
    """
    Get details for a specific email account.
    
    Args:
        email: The email address of the account
        
    Returns:
        Account details including settings, warmup status, and limits.
    """
    client = get_instantly_client()
    return client.get(f"/accounts/{email}")


@tool("Update Lead Interest Status")
def update_lead_interest(
    lead_email: str,
    interest_status: str,
) -> dict[str, Any]:
    """
    Update the interest status of a lead.
    
    Args:
        lead_email: Email address of the lead
        interest_status: New status (e.g., 'interested', 'not_interested', 'meeting_booked')
        
    Returns:
        Updated lead information.
    """
    client = get_instantly_client()
    return client.post("/leads/update-interest-status", {
        "email": lead_email,
        "interest_status": interest_status,
    })


@tool("Create Lead List")
def create_lead_list(name: str) -> dict[str, Any]:
    """
    Create a new lead list in Instantly.
    
    Args:
        name: Name of the lead list
        
    Returns:
        Created lead list with ID.
        
    Example:
        {
            "id": "list_123",
            "name": "Q1 Prospects"
        }
    """
    client = get_instantly_client()
    return client.post("/lead-lists", {"name": name})


@tool("List Lead Lists")
def list_lead_lists(limit: int = 25, skip: int = 0) -> dict[str, Any]:
    """
    List all lead lists in the workspace.
    
    Args:
        limit: Maximum number of lists to return (default 25)
        skip: Number of lists to skip for pagination (default 0)
        
    Returns:
        List of lead lists with their IDs and names.
    """
    client = get_instantly_client()
    return client.get("/lead-lists", params={"limit": limit, "skip": skip})


# Export all tools as a list for easy agent assignment
instantly_tools = [
    list_campaigns,
    get_campaign,
    create_campaign,
    activate_campaign,
    pause_campaign,
    add_leads_to_campaign,
    list_leads,
    get_campaign_analytics,
    list_accounts,
    get_account,
    update_lead_interest,
    create_lead_list,
    list_lead_lists,
]

