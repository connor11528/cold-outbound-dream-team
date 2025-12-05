"""
HeyReach API tools for CrewAI agents.

These tools enable LinkedIn outbound campaign management - 
adding leads to campaigns, sending connection requests, and messages.
"""

from typing import Any

from crewai.tools import tool

from src.tools.heyreach.client import get_heyreach_client


@tool("Check HeyReach API Key")
def check_api_key() -> dict[str, Any]:
    """
    Check if the HeyReach API key is valid and working.
    
    Returns:
        Success status if API key is valid.
    """
    client = get_heyreach_client()
    return client.get("/auth/CheckApiKey")


@tool("List LinkedIn Campaigns")
def list_linkedin_campaigns(
    limit: int = 50,
    offset: int = 0,
    keyword: str | None = None,
    statuses: list[str] | None = None,
) -> dict[str, Any]:
    """
    List all LinkedIn outbound campaigns in HeyReach.
    
    Args:
        limit: Maximum campaigns to return (default 50, max 100)
        offset: Number of campaigns to skip for pagination
        keyword: Optional search keyword for campaign name
        statuses: Optional filter by status (DRAFT, PAUSED, IN_PROGRESS, FINISHED)
        
    Returns:
        List of campaigns with IDs, names, status, and progress stats.
        
    Example:
        {
            "totalCount": 5,
            "items": [
                {
                    "id": 123,
                    "name": "Q1 LinkedIn Outreach",
                    "status": "IN_PROGRESS",
                    "progressStats": {
                        "totalUsers": 100,
                        "totalUsersFinished": 45
                    }
                }
            ]
        }
    """
    client = get_heyreach_client()
    
    data: dict[str, Any] = {
        "limit": min(limit, 100),
        "offset": offset,
    }
    
    if keyword:
        data["keyword"] = keyword
    
    if statuses:
        data["statuses"] = statuses
    
    return client.post("/campaign/GetAll", data)


@tool("Get LinkedIn Campaign Details")
def get_campaign(campaign_id: int) -> dict[str, Any]:
    """
    Get detailed information about a specific LinkedIn campaign.
    
    Args:
        campaign_id: The campaign ID
        
    Returns:
        Full campaign details including settings and progress.
        
    Example:
        {
            "id": 123,
            "name": "Q1 Outreach",
            "status": "IN_PROGRESS",
            "progressStats": {
                "totalUsers": 100,
                "totalUsersInProgress": 30,
                "totalUsersFinished": 50,
                "totalUsersPending": 20
            }
        }
    """
    client = get_heyreach_client()
    return client.get("/campaign/GetById", params={"campaignId": campaign_id})


@tool("Add Leads to LinkedIn Campaign")
def add_leads_to_campaign(
    campaign_id: int,
    leads: list[dict[str, Any]],
    linkedin_account_id: int | None = None,
    resume_paused: bool = True,
) -> dict[str, Any]:
    """
    Add leads to a LinkedIn outbound campaign in HeyReach.
    
    This will add leads to be contacted via LinkedIn - connection requests,
    messages, InMails, etc. based on the campaign sequence.
    
    Args:
        campaign_id: The campaign ID to add leads to
        leads: List of lead dictionaries. Each lead should have:
            - profileUrl: LinkedIn profile URL (required)
            - firstName: Lead's first name
            - lastName: Lead's last name
            - companyName: Lead's company
            - position: Lead's job title
            - emailAddress: Optional email
            - customUserFields: Optional list of {name, value} dicts
        linkedin_account_id: Optional specific LinkedIn account to send from
        resume_paused: Resume campaign if paused (default True)
        
    Returns:
        Count of leads added, updated, and failed.
        
    Example:
        {
            "addedLeadsCount": 10,
            "updatedLeadsCount": 1,
            "failedLeadsCount": 0
        }
    """
    client = get_heyreach_client()
    
    # Format leads as account-lead pairs
    account_lead_pairs = []
    for lead in leads:
        pair: dict[str, Any] = {"lead": lead}
        if linkedin_account_id:
            pair["linkedInAccountId"] = linkedin_account_id
        account_lead_pairs.append(pair)
    
    data = {
        "campaignId": campaign_id,
        "accountLeadPairs": account_lead_pairs,
        "resumePausedCampaign": resume_paused,
        "resumeFinishedCampaign": False,
    }
    
    return client.post("/campaign/AddLeadsToCampaignV2", data)


@tool("Get Leads from LinkedIn Campaign")
def get_leads_from_campaign(
    campaign_id: int,
    limit: int = 100,
    offset: int = 0,
) -> dict[str, Any]:
    """
    Get leads that are in a LinkedIn campaign with their status.
    
    Args:
        campaign_id: The campaign ID
        limit: Maximum leads to return (default 100)
        offset: Number of leads to skip for pagination
        
    Returns:
        List of leads with their campaign status.
        
        Lead statuses: Pending, InSequence, Finished, Paused, Failed
        Connection statuses: None, ConnectionSent, ConnectionAccepted
        Message statuses: None, MessageSent, MessageReply
    """
    client = get_heyreach_client()
    
    data = {
        "campaignId": campaign_id,
        "limit": min(limit, 100),
        "offset": offset,
    }
    
    return client.post("/campaign/GetLeadsFromCampaign", data)


@tool("Pause LinkedIn Campaign")
def pause_campaign(campaign_id: int) -> dict[str, Any]:
    """
    Pause a LinkedIn outbound campaign.
    
    Args:
        campaign_id: The campaign ID to pause
        
    Returns:
        Success status.
    """
    client = get_heyreach_client()
    return client.post(f"/campaign/Pause", data={"campaignId": campaign_id})


@tool("Resume LinkedIn Campaign")
def resume_campaign(campaign_id: int) -> dict[str, Any]:
    """
    Resume a paused LinkedIn outbound campaign.
    
    Args:
        campaign_id: The campaign ID to resume
        
    Returns:
        Success status.
    """
    client = get_heyreach_client()
    return client.post(f"/campaign/Resume", data={"campaignId": campaign_id})


@tool("List LinkedIn Accounts")
def list_linkedin_accounts(
    limit: int = 50,
    offset: int = 0,
    keyword: str | None = None,
) -> dict[str, Any]:
    """
    List all connected LinkedIn accounts in HeyReach.
    
    These are the sender accounts that can be used for outreach.
    
    Args:
        limit: Maximum accounts to return (default 50)
        offset: Number to skip for pagination
        keyword: Optional search keyword
        
    Returns:
        List of LinkedIn accounts with status.
        
    Example:
        {
            "totalCount": 3,
            "items": [
                {
                    "id": 123,
                    "firstName": "John",
                    "lastName": "Doe",
                    "emailAddress": "john@company.com",
                    "isActive": true,
                    "activeCampaigns": 2
                }
            ]
        }
    """
    client = get_heyreach_client()
    
    data: dict[str, Any] = {
        "limit": min(limit, 100),
        "offset": offset,
    }
    
    if keyword:
        data["keyword"] = keyword
    
    return client.post("/li_account/GetAll", data)


@tool("Create Lead List")
def create_lead_list(name: str, list_type: str = "USER_LIST") -> dict[str, Any]:
    """
    Create a new lead list in HeyReach.
    
    Args:
        name: Name for the list
        list_type: Type of list (USER_LIST for leads, COMPANY_LIST for companies)
        
    Returns:
        Created list details with ID.
        
    Example:
        {
            "id": 123,
            "name": "My Lead List",
            "listType": "USER_LIST"
        }
    """
    client = get_heyreach_client()
    
    return client.post("/list/CreateEmptyList", {
        "name": name,
        "type": list_type,
    })


@tool("Add Leads to List")
def add_leads_to_list(
    list_id: int,
    leads: list[dict[str, Any]],
) -> dict[str, Any]:
    """
    Add leads to a lead list in HeyReach.
    
    Note: Adding to a list is different from adding to a campaign.
    Use this for organizing leads before adding them to campaigns.
    
    Args:
        list_id: The list ID to add leads to
        leads: List of lead dictionaries with:
            - profileUrl: LinkedIn profile URL (required)
            - firstName, lastName, companyName, position, etc.
            
    Returns:
        Count of leads added, updated, and failed.
    """
    client = get_heyreach_client()
    
    return client.post("/list/AddLeadsToListV2", {
        "listId": list_id,
        "leads": leads,
    })


@tool("Send LinkedIn Message")
def send_linkedin_message(
    conversation_id: str,
    linkedin_account_id: int,
    message: str,
    subject: str | None = None,
) -> dict[str, Any]:
    """
    Send a message in an existing LinkedIn conversation.
    
    Args:
        conversation_id: The conversation ID
        linkedin_account_id: The LinkedIn account ID to send from
        message: The message text to send
        subject: Optional subject (for InMails)
        
    Returns:
        Success status.
    """
    client = get_heyreach_client()
    
    data: dict[str, Any] = {
        "conversationId": conversation_id,
        "linkedInAccountId": linkedin_account_id,
        "message": message,
    }
    
    if subject:
        data["subject"] = subject
    
    return client.post("/inbox/SendMessage", data)


@tool("Get LinkedIn Conversations")
def get_conversations(
    limit: int = 25,
    offset: int = 0,
    linkedin_account_ids: list[int] | None = None,
    campaign_ids: list[int] | None = None,
    lead_profile_url: str | None = None,
) -> dict[str, Any]:
    """
    Get LinkedIn conversations from the HeyReach inbox.
    
    Args:
        limit: Maximum conversations to return (default 25)
        offset: Number to skip for pagination
        linkedin_account_ids: Optional filter by sender accounts
        campaign_ids: Optional filter by campaigns
        lead_profile_url: Optional filter by specific lead's LinkedIn URL
        
    Returns:
        List of conversations with messages.
        
    Example:
        {
            "totalCount": 50,
            "items": [
                {
                    "id": "conv123",
                    "lastMessageText": "Thanks for connecting!",
                    "lastMessageSender": "THEM",
                    "correspondentProfile": {
                        "firstName": "Jane",
                        "lastName": "Doe"
                    }
                }
            ]
        }
    """
    client = get_heyreach_client()
    
    filters: dict[str, Any] = {}
    
    if linkedin_account_ids:
        filters["linkedInAccountIds"] = linkedin_account_ids
    
    if campaign_ids:
        filters["campaignIds"] = campaign_ids
    
    if lead_profile_url:
        filters["leadProfileUrl"] = lead_profile_url
    
    return client.post("/inbox/GetConversationsV2", {
        "filters": filters,
        "limit": limit,
        "offset": offset,
    })


@tool("Get LinkedIn Campaign Stats")
def get_campaign_stats(
    campaign_ids: list[int] | None = None,
    linkedin_account_ids: list[int] | None = None,
    start_date: str | None = None,
    end_date: str | None = None,
) -> dict[str, Any]:
    """
    Get overall statistics for LinkedIn campaigns.
    
    Args:
        campaign_ids: Optional list of campaign IDs to filter
        linkedin_account_ids: Optional list of LinkedIn account IDs
        start_date: Start date in ISO format (e.g., "2024-01-01T00:00:00.000Z")
        end_date: End date in ISO format
        
    Returns:
        Statistics including connections sent/accepted, messages sent/replied.
        
    Example:
        {
            "overallStats": {
                "connectionsSent": 500,
                "connectionsAccepted": 150,
                "messagesSent": 200,
                "totalMessageReplies": 45,
                "connectionAcceptanceRate": 0.30,
                "messageReplyRate": 0.22
            }
        }
    """
    client = get_heyreach_client()
    
    data: dict[str, Any] = {
        "campaignIds": campaign_ids or [],
        "accountIds": linkedin_account_ids or [],
    }
    
    if start_date:
        data["startDate"] = start_date
    if end_date:
        data["endDate"] = end_date
    
    return client.post("/stats/GetOverallStats", data)


# Export all tools as a list for easy agent assignment
heyreach_tools = [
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
]

