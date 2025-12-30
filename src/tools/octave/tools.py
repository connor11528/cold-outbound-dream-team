"""
Octave API tools for CrewAI agents.

These tools wrap the Octave API v2 endpoints for use by agents.
Provides lead qualification, prospecting, and email sequence generation.

API Documentation: https://docs.octavehq.com/v2-api-reference
"""

from typing import Any

from crewai.tools import tool

from src.tools.octave.client import get_octave_client


@tool("List Octave Agents")
def list_octave_agents(
    agent_type: str | None = None,
    limit: int = 10,
) -> dict[str, Any]:
    """
    List all available Octave agents in the workspace.

    Args:
        agent_type: Filter by agent type. Options:
            - PROSPECTOR: Find new leads
            - CONTENT: Generate content
            - EMAIL: Email-specific content
            - ENRICH_PERSON: Enrich person data
            - ENRICH_COMPANY: Enrich company data
            - QUALIFY_PERSON: Score/qualify people
            - QUALIFY_COMPANY: Score/qualify companies
            - CALL_PREP: Prepare for sales calls
            - CONTEXT: General context
        limit: Maximum number of agents to return (default 10)

    Returns:
        List of agents with their IDs, names, types, and descriptions.

    Example:
        {
            "hasNext": false,
            "total": 5,
            "data": [
                {
                    "oId": "agent_abc123",
                    "name": "ICP Qualifier",
                    "description": "Qualifies leads against our ICP",
                    "type": "QUALIFY_PERSON",
                    "costToRun": 1,
                    "steps": 3
                }
            ]
        }
    """
    client = get_octave_client()
    params: dict[str, Any] = {"limit": limit}
    if agent_type:
        params["type"] = agent_type
    return client.get("/agents/list", params=params)


@tool("Qualify Person with Octave")
def qualify_person(
    agent_oid: str,
    email: str | None = None,
    first_name: str | None = None,
    job_title: str | None = None,
    company_domain: str | None = None,
    company_name: str | None = None,
    linkedin_profile: str | None = None,
) -> dict[str, Any]:
    """
    Qualify a person lead against a target persona using Octave.

    Returns a qualification score and detailed rationale for how well
    the person matches your ideal customer profile.

    Args:
        agent_oid: The Octave agent ID (oId) for the qualify-person agent.
                   You can find this in the Octave dashboard or via list_octave_agents.
        email: Email address of the person to qualify
        first_name: First name of the person
        job_title: Job title of the person
        company_domain: Domain of the person's company (e.g., "acme.com")
        company_name: Name of the person's company
        linkedin_profile: LinkedIn profile URL of the person

    Returns:
        Qualification result with score, rationale, and detailed analysis.

    Example:
        {
            "found": true,
            "data": {
                "score": 85,
                "rationale": "Strong fit based on job title and company size",
                "product": {
                    "name": "Enterprise Plan",
                    "qualification": {
                        "score": 85,
                        "rationale": "Decision maker at target company size",
                        "answers": [
                            {
                                "question": "Is this a decision maker?",
                                "answer": "Yes",
                                "confidence": "HIGH"
                            }
                        ]
                    }
                },
                "person": {
                    "firstName": "John",
                    "lastName": "Doe",
                    "jobTitle": "VP Sales",
                    "companyName": "Acme Corp"
                }
            }
        }
    """
    client = get_octave_client()

    data: dict[str, Any] = {"agentOId": agent_oid}

    if email:
        data["email"] = email
    if first_name:
        data["firstName"] = first_name
    if job_title:
        data["jobTitle"] = job_title
    if company_domain:
        data["companyDomain"] = company_domain
    if company_name:
        data["companyName"] = company_name
    if linkedin_profile:
        data["linkedInProfile"] = linkedin_profile

    return client.post("/agents/qualify-person/run", data)


@tool("Qualify Company with Octave")
def qualify_company(
    agent_oid: str,
    company_domain: str | None = None,
    company_name: str | None = None,
    linkedin_url: str | None = None,
) -> dict[str, Any]:
    """
    Qualify a company against your target segment using Octave.

    Returns a qualification score and detailed rationale for how well
    the company matches your ideal customer profile.

    Args:
        agent_oid: The Octave agent ID (oId) for the qualify-company agent.
                   You can find this in the Octave dashboard or via list_octave_agents.
        company_domain: Domain of the company (e.g., "acme.com")
        company_name: Name of the company
        linkedin_url: LinkedIn company page URL

    Returns:
        Qualification result with score, rationale, and company analysis.

    Example:
        {
            "found": true,
            "data": {
                "score": 90,
                "rationale": "Excellent fit - right size, industry, and growth stage",
                "company": {
                    "name": "Acme Corp",
                    "domain": "acme.com",
                    "industry": "SaaS",
                    "employeeCount": 150,
                    "description": "Leading provider of..."
                }
            }
        }
    """
    client = get_octave_client()

    data: dict[str, Any] = {"agentOId": agent_oid}

    if company_domain:
        data["companyDomain"] = company_domain
    if company_name:
        data["companyName"] = company_name
    if linkedin_url:
        data["linkedInUrl"] = linkedin_url

    return client.post("/agents/qualify-company/run", data)


@tool("Run Octave Prospector")
def run_prospector(
    agent_oid: str,
    limit: int = 25,
) -> dict[str, Any]:
    """
    Run the Octave Prospector agent to find new leads.

    The Prospector uses your configured persona, segment, and ICP criteria
    to discover new prospects that match your ideal customer profile.

    Args:
        agent_oid: The Octave agent ID (oId) for the prospector agent.
                   You can find this in the Octave dashboard or via list_octave_agents.
        limit: Maximum number of prospects to return (default 25)

    Returns:
        List of discovered prospects with their profile data.

    Example:
        {
            "found": true,
            "data": {
                "prospects": [
                    {
                        "firstName": "Jane",
                        "lastName": "Smith",
                        "email": "jane@company.com",
                        "jobTitle": "VP Marketing",
                        "companyName": "Target Corp",
                        "companyDomain": "target.com",
                        "linkedInUrl": "https://linkedin.com/in/janesmith",
                        "score": 92
                    }
                ],
                "total": 25
            }
        }
    """
    client = get_octave_client()

    data: dict[str, Any] = {
        "agentOId": agent_oid,
        "limit": limit,
    }

    return client.post("/agents/prospector/run", data)


@tool("Generate Email Sequence with Octave")
def generate_sequence(
    agent_oid: str,
    email: str | None = None,
    first_name: str | None = None,
    last_name: str | None = None,
    job_title: str | None = None,
    company_domain: str | None = None,
    company_name: str | None = None,
    linkedin_profile: str | None = None,
) -> dict[str, Any]:
    """
    Generate a personalized email sequence using Octave's Sequence Agent.

    Creates multi-step email content tailored to the specific prospect,
    using your configured messaging, use cases, and proof points.

    Args:
        agent_oid: The Octave agent ID (oId) for the sequence agent.
                   You can find this in the Octave dashboard or via list_octave_agents.
        email: Email address of the prospect
        first_name: First name of the prospect
        last_name: Last name of the prospect
        job_title: Job title of the prospect
        company_domain: Domain of the prospect's company
        company_name: Name of the prospect's company
        linkedin_profile: LinkedIn profile URL of the prospect

    Returns:
        Generated email sequence with subject lines and body content.

    Example:
        {
            "found": true,
            "data": {
                "sequence": [
                    {
                        "step": 1,
                        "subject": "Quick question about {{company}}'s growth",
                        "body": "Hi {{firstName}},\\n\\nI noticed...",
                        "waitDays": 0
                    },
                    {
                        "step": 2,
                        "subject": "Re: Quick question",
                        "body": "Hi {{firstName}},\\n\\nJust following up...",
                        "waitDays": 3
                    }
                ]
            }
        }
    """
    client = get_octave_client()

    data: dict[str, Any] = {"agentOId": agent_oid}

    if email:
        data["email"] = email
    if first_name:
        data["firstName"] = first_name
    if last_name:
        data["lastName"] = last_name
    if job_title:
        data["jobTitle"] = job_title
    if company_domain:
        data["companyDomain"] = company_domain
    if company_name:
        data["companyName"] = company_name
    if linkedin_profile:
        data["linkedInProfile"] = linkedin_profile

    return client.post("/agents/sequence/run", data)


# Export all tools as a list for easy agent assignment
octave_tools = [
    list_octave_agents,
    qualify_person,
    qualify_company,
    run_prospector,
    generate_sequence,
]

