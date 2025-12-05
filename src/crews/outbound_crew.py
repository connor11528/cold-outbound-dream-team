"""
Outbound Crew - The Cold Outbound Dream Team orchestration.

This module defines the CrewAI crew that coordinates all agents
for lead enrichment and campaign management workflows.
"""

from pathlib import Path
from typing import Any

from crewai import Crew, Task, Process

from src.agents import (
    create_supervisor_agent,
    create_leadmagic_agent,
    create_instantly_agent,
    create_firecrawl_agent,
    create_lookalike_agent,
    create_heyreach_agent,
)
from src.config import get_settings
from src.utils.csv_handler import CSVHandler, CSVAnalysisResult, analyze_csv_columns


class OutboundCrew:
    """
    The Cold Outbound Dream Team crew.
    
    Orchestrates multiple specialized agents to:
    - Analyze and enrich lead data
    - Find and validate email addresses
    - Scrape company websites for context
    - Create and manage email campaigns (Instantly)
    - Create and manage LinkedIn campaigns (HeyReach)
    - Expand audiences with lookalike companies/people
    """
    
    def __init__(self):
        """Initialize the Outbound Crew with all agents."""
        self.settings = get_settings()
        
        # Create agents
        self.supervisor = create_supervisor_agent()
        self.leadmagic_agent = create_leadmagic_agent()
        self.instantly_agent = create_instantly_agent()
        self.firecrawl_agent = create_firecrawl_agent()
        self.lookalike_agent = create_lookalike_agent()
        self.heyreach_agent = create_heyreach_agent()
    
    def analyze_csv(self, csv_path: str | Path) -> CSVAnalysisResult:
        """
        Analyze a CSV file to understand enrichment needs.
        
        Args:
            csv_path: Path to the CSV file
            
        Returns:
            CSVAnalysisResult with column analysis and recommendations
        """
        return analyze_csv_columns(csv_path)
    
    def create_enrichment_tasks(
        self,
        csv_handler: CSVHandler,
        enrich_emails: bool = True,
        validate_emails: bool = True,
        scrape_websites: bool = True,
    ) -> list[Task]:
        """
        Create tasks based on CSV analysis.
        
        Args:
            csv_handler: Initialized CSV handler with loaded data
            enrich_emails: Whether to find missing emails
            validate_emails: Whether to validate existing emails
            scrape_websites: Whether to scrape company websites
            
        Returns:
            List of tasks to execute
        """
        tasks = []
        analysis = csv_handler.analysis
        
        # Task 1: Analyze the data (Supervisor)
        analyze_task = Task(
            description=(
                f"Analyze the lead data to create an enrichment strategy.\n\n"
                f"Data Summary:\n"
                f"- Total rows: {analysis.total_rows}\n"
                f"- Has email column: {analysis.has_email}\n"
                f"- Missing emails: {analysis.missing_emails_count}\n"
                f"- Has LinkedIn: {analysis.has_linkedin}\n"
                f"- Has website: {analysis.has_website}\n"
                f"- Has company: {analysis.has_company}\n\n"
                f"Recommendations: {', '.join(analysis.enrichment_recommendations)}\n\n"
                f"Create a prioritized enrichment plan for this data."
            ),
            expected_output=(
                "A structured enrichment plan with:\n"
                "1. Priority order of enrichment tasks\n"
                "2. Which leads need which type of enrichment\n"
                "3. Estimated API calls needed\n"
                "4. Any data quality issues identified"
            ),
            agent=self.supervisor,
        )
        tasks.append(analyze_task)
        
        # Task 2: Enrich emails if needed
        if enrich_emails and analysis.missing_emails_count > 0:
            rows_needing_email = csv_handler.get_rows_needing_email()
            sample_rows = rows_needing_email.head(5).to_dict(orient="records")
            
            email_task = Task(
                description=(
                    f"Find email addresses for {len(rows_needing_email)} leads "
                    f"that are missing emails.\n\n"
                    f"Sample leads needing emails:\n"
                    f"{sample_rows}\n\n"
                    f"Use the Email Finder tool to find business emails. "
                    f"For each lead, you'll need their name and company domain."
                ),
                expected_output=(
                    "A list of found email addresses with:\n"
                    "- Lead identifier (row number or name)\n"
                    "- Found email address\n"
                    "- Confidence score\n"
                    "- Any issues encountered"
                ),
                agent=self.leadmagic_agent,
                context=[analyze_task],
            )
            tasks.append(email_task)
        
        # Task 3: Validate existing emails
        if validate_emails and analysis.has_email:
            rows_with_email = csv_handler.get_rows_with_email()
            email_count = len(rows_with_email)
            
            if email_count > 0:
                validate_task = Task(
                    description=(
                        f"Validate {email_count} existing email addresses "
                        f"to check deliverability.\n\n"
                        f"Use the Email Validation tool for each email. "
                        f"Flag any emails that are invalid, risky, or undeliverable."
                    ),
                    expected_output=(
                        "A validation report with:\n"
                        "- Total emails validated\n"
                        "- Valid emails count\n"
                        "- Invalid/risky emails list\n"
                        "- Recommendations for invalid emails"
                    ),
                    agent=self.leadmagic_agent,
                    context=[analyze_task],
                )
                tasks.append(validate_task)
        
        # Task 4: Scrape company websites
        if scrape_websites and analysis.has_website:
            scrape_task = Task(
                description=(
                    f"Scrape company websites to gather intelligence for "
                    f"personalized outreach.\n\n"
                    f"For each lead with a website, extract:\n"
                    f"- Company description\n"
                    f"- Industry/sector\n"
                    f"- Key products/services\n"
                    f"- Recent news or achievements\n"
                    f"- Any other personalization opportunities"
                ),
                expected_output=(
                    "Company intelligence report with:\n"
                    "- Company summaries\n"
                    "- Key personalization points\n"
                    "- Suggested outreach angles\n"
                    "- Any websites that couldn't be scraped"
                ),
                agent=self.firecrawl_agent,
                context=[analyze_task],
            )
            tasks.append(scrape_task)
        
        return tasks
    
    def create_campaign_task(
        self,
        campaign_name: str,
        leads: list[dict[str, Any]],
    ) -> Task:
        """
        Create a task to set up a campaign in Instantly.
        
        Args:
            campaign_name: Name for the new campaign
            leads: List of enriched lead dictionaries
            
        Returns:
            Campaign creation task
        """
        return Task(
            description=(
                f"Create a new campaign in Instantly called '{campaign_name}' "
                f"and import {len(leads)} enriched leads.\n\n"
                f"Steps:\n"
                f"1. Create the campaign\n"
                f"2. Import all leads with their enriched data\n"
                f"3. Verify the import was successful\n"
                f"4. Return campaign details and lead count"
            ),
            expected_output=(
                "Campaign creation report with:\n"
                "- Campaign ID\n"
                "- Campaign name\n"
                "- Number of leads imported\n"
                "- Any import issues\n"
                "- Next steps recommendation"
            ),
            agent=self.instantly_agent,
        )
    
    def run_enrichment(
        self,
        csv_path: str | Path,
        output_path: str | Path | None = None,
        enrich_emails: bool = True,
        validate_emails: bool = True,
        scrape_websites: bool = True,
    ) -> dict[str, Any]:
        """
        Run the full enrichment workflow on a CSV file.
        
        Args:
            csv_path: Path to input CSV
            output_path: Optional path for enriched output
            enrich_emails: Whether to find missing emails
            validate_emails: Whether to validate existing emails
            scrape_websites: Whether to scrape company websites
            
        Returns:
            Dictionary with enrichment results and output path
        """
        # Load and analyze CSV
        csv_handler = CSVHandler(csv_path)
        
        # Create tasks
        tasks = self.create_enrichment_tasks(
            csv_handler,
            enrich_emails=enrich_emails,
            validate_emails=validate_emails,
            scrape_websites=scrape_websites,
        )
        
        # Create and run crew
        crew = Crew(
            agents=[
                self.supervisor,
                self.leadmagic_agent,
                self.instantly_agent,
                self.firecrawl_agent,
                self.lookalike_agent,
                self.heyreach_agent,
            ],
            tasks=tasks,
            process=Process.sequential,
            verbose=self.settings.verbose,
        )
        
        result = crew.kickoff()
        
        # Save enriched data
        saved_path = csv_handler.save(output_path)
        
        return {
            "result": result,
            "output_path": str(saved_path),
            "analysis": csv_handler.analysis.model_dump(),
        }
    
    def run_campaign_creation(
        self,
        csv_path: str | Path,
        campaign_name: str,
    ) -> dict[str, Any]:
        """
        Run enrichment and then create a campaign with the leads.
        
        Args:
            csv_path: Path to input CSV
            campaign_name: Name for the Instantly campaign
            
        Returns:
            Dictionary with enrichment and campaign results
        """
        # First run enrichment
        enrichment_result = self.run_enrichment(csv_path)
        
        # Load enriched data
        csv_handler = CSVHandler(enrichment_result["output_path"])
        leads = csv_handler.to_lead_list()
        
        # Create campaign task
        campaign_task = self.create_campaign_task(campaign_name, leads)
        
        # Run campaign creation
        crew = Crew(
            agents=[self.instantly_agent],
            tasks=[campaign_task],
            process=Process.sequential,
            verbose=self.settings.verbose,
        )
        
        campaign_result = crew.kickoff()
        
        return {
            "enrichment_result": enrichment_result,
            "campaign_result": campaign_result,
            "leads_count": len(leads),
        }
    
    def create_lookalike_task(
        self,
        seed_domains: list[str],
        expansion_factor: int = 10,
        find_people: bool = True,
        job_titles: list[str] | None = None,
    ) -> list[Task]:
        """
        Create tasks for lookalike audience expansion.
        
        Args:
            seed_domains: List of seed company domains
            expansion_factor: How many lookalikes per seed
            find_people: Whether to also find decision makers
            job_titles: Job titles to look for (if find_people=True)
            
        Returns:
            List of lookalike tasks
        """
        tasks = []
        
        # Task 1: Find lookalike companies
        company_task = Task(
            description=(
                f"Find companies similar to these seed domains: {seed_domains}\n\n"
                f"Use the 'Expand Company List' tool to find {expansion_factor} "
                f"lookalike companies for each seed.\n\n"
                f"Focus on finding companies that:\n"
                f"- Are in similar industries\n"
                f"- Have similar company sizes\n"
                f"- Use similar technologies\n"
                f"- Are likely to have similar needs"
            ),
            expected_output=(
                "A list of lookalike companies with:\n"
                "- Company domain\n"
                "- Company name\n"
                "- Industry\n"
                "- Company size\n"
                "- Relevance score\n"
                "- Why they're similar to the seeds"
            ),
            agent=self.lookalike_agent,
        )
        tasks.append(company_task)
        
        # Task 2: Find decision makers at lookalike companies
        if find_people:
            titles = job_titles or ["CEO", "VP Sales", "VP Marketing", "CTO"]
            
            people_task = Task(
                description=(
                    f"Find decision makers at the lookalike companies.\n\n"
                    f"Target job titles: {titles}\n\n"
                    f"Use the 'Find Decision Makers' tool to identify "
                    f"the right contacts at each company."
                ),
                expected_output=(
                    "A list of decision makers with:\n"
                    "- Name\n"
                    "- Job title\n"
                    "- Company\n"
                    "- LinkedIn URL\n"
                    "- Email (if available)"
                ),
                agent=self.lookalike_agent,
                context=[company_task],
            )
            tasks.append(people_task)
        
        return tasks
    
    def run_audience_expansion(
        self,
        seed_domains: list[str],
        expansion_factor: int = 10,
        find_people: bool = True,
        job_titles: list[str] | None = None,
        output_path: str | Path | None = None,
    ) -> dict[str, Any]:
        """
        Run audience expansion to find lookalike companies and people.
        
        Args:
            seed_domains: List of seed company domains
            expansion_factor: How many lookalikes per seed
            find_people: Whether to also find decision makers
            job_titles: Job titles to target
            output_path: Optional path for output CSV
            
        Returns:
            Dictionary with expansion results
        """
        # Create tasks
        tasks = self.create_lookalike_task(
            seed_domains=seed_domains,
            expansion_factor=expansion_factor,
            find_people=find_people,
            job_titles=job_titles,
        )
        
        # Create and run crew
        crew = Crew(
            agents=[self.supervisor, self.lookalike_agent],
            tasks=tasks,
            process=Process.sequential,
            verbose=self.settings.verbose,
        )
        
        result = crew.kickoff()
        
        return {
            "result": result,
            "seed_domains": seed_domains,
            "expansion_factor": expansion_factor,
        }
    
    def create_linkedin_campaign_task(
        self,
        campaign_id: int,
        leads: list[dict[str, Any]],
    ) -> Task:
        """
        Create a task to add leads to a LinkedIn campaign in HeyReach.
        
        Args:
            campaign_id: HeyReach campaign ID
            leads: List of lead dictionaries with LinkedIn profile URLs
            
        Returns:
            LinkedIn campaign task
        """
        return Task(
            description=(
                f"Add {len(leads)} leads to the LinkedIn campaign (ID: {campaign_id}) "
                f"in HeyReach for automated outreach.\n\n"
                f"Steps:\n"
                f"1. Verify the campaign exists and check its status\n"
                f"2. Add all leads with their LinkedIn profile URLs\n"
                f"3. Verify the import was successful\n"
                f"4. Return campaign details and lead count\n\n"
                f"Each lead should have:\n"
                f"- profileUrl: LinkedIn profile URL (required)\n"
                f"- firstName, lastName, companyName, position"
            ),
            expected_output=(
                "LinkedIn campaign import report with:\n"
                "- Campaign ID and name\n"
                "- Number of leads added\n"
                "- Number of leads updated\n"
                "- Any failures\n"
                "- Campaign status"
            ),
            agent=self.heyreach_agent,
        )
    
    def run_linkedin_outbound(
        self,
        csv_path: str | Path,
        campaign_id: int,
        enrich_first: bool = True,
    ) -> dict[str, Any]:
        """
        Run enrichment and then add leads to a LinkedIn campaign.
        
        Args:
            csv_path: Path to input CSV (must have LinkedIn URLs)
            campaign_id: HeyReach campaign ID to add leads to
            enrich_first: Whether to enrich leads before adding
            
        Returns:
            Dictionary with enrichment and LinkedIn campaign results
        """
        csv_handler = CSVHandler(csv_path)
        leads = csv_handler.to_lead_list()
        
        tasks = []
        
        # Optionally run enrichment first
        if enrich_first:
            enrich_tasks = self.create_enrichment_tasks(
                csv_handler,
                enrich_emails=True,
                validate_emails=False,
                scrape_websites=False,
            )
            tasks.extend(enrich_tasks)
        
        # Add LinkedIn campaign task
        linkedin_task = self.create_linkedin_campaign_task(campaign_id, leads)
        tasks.append(linkedin_task)
        
        # Run crew
        crew = Crew(
            agents=[
                self.supervisor,
                self.leadmagic_agent,
                self.heyreach_agent,
            ],
            tasks=tasks,
            process=Process.sequential,
            verbose=self.settings.verbose,
        )
        
        result = crew.kickoff()
        
        return {
            "result": result,
            "campaign_id": campaign_id,
            "leads_count": len(leads),
        }

