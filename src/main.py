"""
Cold Outbound Dream Team - CLI Entry Point

A multi-agent system for cold outbound lead enrichment and campaign management.
"""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn

from src.crews.outbound_crew import OutboundCrew
from src.utils.csv_handler import analyze_csv_columns

app = typer.Typer(
    name="outbound",
    help="Cold Outbound Dream Team - Multi-agent lead enrichment and campaign management",
    add_completion=False,
)
console = Console()


@app.command()
def analyze(
    csv_path: Path = typer.Argument(
        ...,
        help="Path to the CSV file to analyze",
        exists=True,
        readable=True,
    ),
):
    """
    Analyze a CSV file to understand enrichment needs.

    This command examines your lead data and provides recommendations
    for which enrichment operations would be most valuable.
    """
    console.print(Panel.fit(
        "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
        "[dim]Analyzing your lead data...[/dim]",
        border_style="blue",
    ))

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        progress.add_task("Analyzing CSV structure...", total=None)
        analysis = analyze_csv_columns(csv_path)

    # Display results
    console.print("\n[bold]CSV Analysis Results[/bold]\n")

    # Summary table
    summary_table = Table(title="Data Summary", show_header=False)
    summary_table.add_column("Metric", style="cyan")
    summary_table.add_column("Value", style="green")

    summary_table.add_row("Total Rows", str(analysis.total_rows))
    summary_table.add_row("Total Columns", str(analysis.total_columns))
    summary_table.add_row("Has Email Column", "Yes" if analysis.has_email else "No")
    summary_table.add_row("Missing Emails", str(analysis.missing_emails_count))
    summary_table.add_row("Has LinkedIn", "Yes" if analysis.has_linkedin else "No")
    summary_table.add_row("Has Website", "Yes" if analysis.has_website else "No")
    summary_table.add_row("Has Company", "Yes" if analysis.has_company else "No")
    summary_table.add_row("Has Phone", "Yes" if analysis.has_phone else "No")

    console.print(summary_table)

    # Column details
    console.print("\n[bold]Column Details[/bold]\n")

    col_table = Table(title="Columns")
    col_table.add_column("Name", style="cyan")
    col_table.add_column("Type", style="dim")
    col_table.add_column("Non-Null", justify="right")
    col_table.add_column("Null", justify="right")
    col_table.add_column("Detected As", style="yellow")

    for col in analysis.columns:
        detected = []
        if col.is_email_column:
            detected.append("Email")
        if col.is_name_column:
            detected.append("Name")
        if col.is_company_column:
            detected.append("Company")
        if col.is_linkedin_column:
            detected.append("LinkedIn")
        if col.is_website_column:
            detected.append("Website")
        if col.is_phone_column:
            detected.append("Phone")

        col_table.add_row(
            col.name,
            col.dtype,
            str(col.non_null_count),
            str(col.null_count),
            ", ".join(detected) if detected else "-",
        )

    console.print(col_table)

    # Recommendations
    if analysis.enrichment_recommendations:
        console.print("\n[bold]Enrichment Recommendations[/bold]\n")
        for i, rec in enumerate(analysis.enrichment_recommendations, 1):
            console.print(f"  {i}. {rec}")

    console.print("\n[dim]Run 'outbound enrich' to start enrichment[/dim]")


@app.command()
def enrich(
    csv_path: Path = typer.Argument(
        ...,
        help="Path to the CSV file to enrich",
        exists=True,
        readable=True,
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output", "-o",
        help="Output path for enriched CSV (default: adds '_enriched' suffix)",
    ),
    skip_email_finder: bool = typer.Option(
        False,
        "--skip-email-finder",
        help="Skip finding missing emails",
    ),
    skip_validation: bool = typer.Option(
        False,
        "--skip-validation",
        help="Skip email validation",
    ),
    skip_scraping: bool = typer.Option(
        False,
        "--skip-scraping",
        help="Skip website scraping",
    ),
):
    """
    Enrich a CSV file with lead data.

    This command runs the full enrichment workflow:
    1. Analyzes your CSV to determine needs
    2. Finds missing email addresses
    3. Validates existing emails
    4. Scrapes company websites for context
    """
    console.print(Panel.fit(
        "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
        "[dim]Starting enrichment workflow...[/dim]",
        border_style="blue",
    ))

    try:
        crew = OutboundCrew()

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task("Running enrichment agents...", total=None)

            result = crew.run_enrichment(
                csv_path=csv_path,
                output_path=output,
                enrich_emails=not skip_email_finder,
                validate_emails=not skip_validation,
                scrape_websites=not skip_scraping,
            )

        console.print("\n[bold green]Enrichment Complete![/bold green]\n")
        console.print(f"Output saved to: [cyan]{result['output_path']}[/cyan]")

        # Show summary
        analysis = result["analysis"]
        console.print(f"\nProcessed {analysis['total_rows']} leads")

    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)


@app.command()
def campaign(
    csv_path: Path = typer.Argument(
        ...,
        help="Path to the CSV file with leads",
        exists=True,
        readable=True,
    ),
    name: str = typer.Option(
        ...,
        "--name", "-n",
        help="Name for the Instantly campaign",
    ),
    skip_enrichment: bool = typer.Option(
        False,
        "--skip-enrichment",
        help="Skip enrichment, use data as-is",
    ),
):
    """
    Enrich leads and create an Instantly campaign.

    This command:
    1. Enriches your lead data
    2. Creates a new campaign in Instantly
    3. Imports all leads to the campaign
    """
    console.print(Panel.fit(
        "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
        f"[dim]Creating campaign: {name}[/dim]",
        border_style="blue",
    ))

    try:
        crew = OutboundCrew()

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            if skip_enrichment:
                progress.add_task("Creating campaign...", total=None)
                from src.utils.csv_handler import CSVHandler
                csv_handler = CSVHandler(csv_path)
                leads = csv_handler.to_lead_list()

                # Just create campaign task
                from crewai import Crew, Process
                campaign_task = crew.create_campaign_task(name, leads)
                crew_instance = Crew(
                    agents=[crew.instantly_agent],
                    tasks=[campaign_task],
                    process=Process.sequential,
                    verbose=crew.settings.verbose,
                )
                result = {"campaign_result": crew_instance.kickoff(), "leads_count": len(leads)}
            else:
                progress.add_task("Enriching leads and creating campaign...", total=None)
                result = crew.run_campaign_creation(csv_path, name)

        console.print("\n[bold green]Campaign Created![/bold green]\n")
        console.print(f"Leads imported: {result['leads_count']}")

    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)


@app.command()
def expand(
    domains: str = typer.Argument(
        ...,
        help="Comma-separated list of seed company domains (e.g., 'stripe.com,shopify.com')",
    ),
    factor: int = typer.Option(
        10,
        "--factor", "-f",
        help="How many lookalike companies per seed (default: 10)",
    ),
    find_people: bool = typer.Option(
        True,
        "--find-people/--no-people",
        help="Also find decision makers at lookalike companies",
    ),
    titles: Optional[str] = typer.Option(
        None,
        "--titles", "-t",
        help="Comma-separated job titles to target (e.g., 'CEO,VP Sales')",
    ),
    use_octave: bool = typer.Option(
        False,
        "--use-octave",
        help="Use Octave Prospector instead of Ocean.io for expansion",
    ),
    octave_agent_oid: Optional[str] = typer.Option(
        None,
        "--octave-agent",
        help="Octave prospector agent ID (required if --use-octave is set)",
    ),
):
    """
    Expand your audience with lookalike companies and people.

    This command uses Ocean.io (default) or Octave Prospector to find companies
    similar to your seed domains and optionally identifies decision makers.

    Example:
        outbound expand "stripe.com,square.com" --factor 20 --titles "CEO,CTO"
        outbound expand "stripe.com" --use-octave --octave-agent agent_abc123
    """
    if use_octave:
        # Use Octave Prospector
        if not octave_agent_oid:
            console.print("[bold red]Error:[/bold red] --octave-agent is required when using --use-octave")
            raise typer.Exit(1)

        console.print(Panel.fit(
            "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
            "[dim]Finding prospects with Octave...[/dim]",
            border_style="blue",
        ))

        console.print(f"\n[bold]Octave Agent:[/bold] {octave_agent_oid}")
        console.print(f"[bold]Limit:[/bold] {factor}")

        try:
            crew = OutboundCrew()

            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
            ) as progress:
                progress.add_task("Running Octave Prospector...", total=None)

                result = crew.run_octave_prospecting(
                    agent_oid=octave_agent_oid,
                    limit=factor,
                )

            console.print("\n[bold green]Prospecting Complete![/bold green]\n")
            console.print(f"Requested {factor} prospects from Octave")

        except Exception as e:
            console.print(f"\n[bold red]Error:[/bold red] {e}")
            raise typer.Exit(1)
    else:
        # Use Ocean.io (default)
        console.print(Panel.fit(
            "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
            "[dim]Finding lookalike companies...[/dim]",
            border_style="blue",
        ))

        # Parse domains
        seed_domains = [d.strip() for d in domains.split(",") if d.strip()]

        if not seed_domains:
            console.print("[bold red]Error:[/bold red] No valid domains provided")
            raise typer.Exit(1)

        # Parse titles if provided
        job_titles = None
        if titles:
            job_titles = [t.strip() for t in titles.split(",") if t.strip()]

        console.print(f"\n[bold]Seed Companies:[/bold] {', '.join(seed_domains)}")
        console.print(f"[bold]Expansion Factor:[/bold] {factor}x")
        console.print(f"[bold]Find People:[/bold] {'Yes' if find_people else 'No'}")
        if job_titles:
            console.print(f"[bold]Target Titles:[/bold] {', '.join(job_titles)}")

        try:
            crew = OutboundCrew()

            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
            ) as progress:
                progress.add_task("Running lookalike expansion agents...", total=None)

                result = crew.run_audience_expansion(
                    seed_domains=seed_domains,
                    expansion_factor=factor,
                    find_people=find_people,
                    job_titles=job_titles,
                )

            console.print("\n[bold green]Expansion Complete![/bold green]\n")
            console.print(f"Found lookalikes for {len(seed_domains)} seed companies")

        except Exception as e:
            console.print(f"\n[bold red]Error:[/bold red] {e}")
            raise typer.Exit(1)


@app.command()
def qualify(
    csv_path: Path = typer.Argument(
        ...,
        help="Path to the CSV file with leads to qualify",
        exists=True,
        readable=True,
    ),
    agent_oid: str = typer.Option(
        ...,
        "--agent", "-a",
        help="Octave qualification agent ID (oId)",
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output", "-o",
        help="Output path for qualified CSV (default: adds '_qualified' suffix)",
    ),
    skip_companies: bool = typer.Option(
        False,
        "--skip-companies",
        help="Skip company qualification, only qualify people",
    ),
):
    """
    Qualify leads against your target persona using Octave.

    This command scores each lead against your ideal customer profile
    and provides qualification rationale.

    Example:
        outbound qualify leads.csv --agent agent_abc123
    """
    console.print(Panel.fit(
        "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
        "[dim]Qualifying leads with Octave...[/dim]",
        border_style="blue",
    ))

    console.print(f"\n[bold]Octave Agent:[/bold] {agent_oid}")
    console.print(f"[bold]Qualify Companies:[/bold] {'No' if skip_companies else 'Yes'}")

    try:
        crew = OutboundCrew()

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            progress.add_task("Running Octave qualification...", total=None)

            result = crew.run_qualification(
                csv_path=csv_path,
                agent_oid=agent_oid,
                qualify_companies=not skip_companies,
                output_path=output,
            )

        console.print("\n[bold green]Qualification Complete![/bold green]\n")
        console.print(f"Qualified {result['leads_count']} leads")
        console.print(f"Output saved to: [cyan]{result['output_path']}[/cyan]")

    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)


@app.command()
def content(
    csv_path: Path = typer.Argument(
        ...,
        help="Path to the CSV file with leads",
        exists=True,
        readable=True,
    ),
    agent_oid: str = typer.Option(
        ...,
        "--agent", "-a",
        help="Octave sequence agent ID (oId)",
    ),
):
    """
    Generate personalized email sequences using Octave.

    This command creates multi-step email content tailored to each prospect
    using your configured messaging and proof points.

    Example:
        outbound content leads.csv --agent agent_xyz789
    """
    console.print(Panel.fit(
        "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
        "[dim]Generating email content with Octave...[/dim]",
        border_style="blue",
    ))

    console.print(f"\n[bold]Octave Agent:[/bold] {agent_oid}")

    try:
        crew = OutboundCrew()

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            progress.add_task("Running Octave Sequence agent...", total=None)

            result = crew.run_email_content_generation(
                csv_path=csv_path,
                agent_oid=agent_oid,
            )

        console.print("\n[bold green]Content Generation Complete![/bold green]\n")
        console.print(f"Generated email sequences for {result['leads_count']} leads")

    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)


@app.command()
def credits():
    """
    Check available API credits.

    Displays remaining credits for LeadMagic and Ocean.io.
    """
    console.print(Panel.fit(
        "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
        "[dim]Checking API credits...[/dim]",
        border_style="blue",
    ))

    try:
        from src.tools.leadmagic import check_credits as lm_credits
        from src.tools.ocean import get_credit_balance as ocean_credits

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            progress.add_task("Fetching credit balances...", total=None)
            lm_result = lm_credits.run()

        console.print("\n[bold]LeadMagic Credits[/bold]")
        console.print(f"Available: [green]{lm_result.get('credits', 'Unknown')}[/green]")

        try:
            ocean_result = ocean_credits.run()
            console.print("\n[bold]Ocean.io Credits[/bold]")
            console.print(f"Standard: [green]{ocean_result.get('standardCredits', 'Unknown')}[/green]")
            console.print(f"Email: [green]{ocean_result.get('emailCredits', 'Unknown')}[/green]")
            console.print(f"Phone: [green]{ocean_result.get('phoneCredits', 'Unknown')}[/green]")
        except Exception:
            console.print("\n[dim]Ocean.io credits not available[/dim]")

    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)


@app.command()
def version():
    """Show version information."""
    from src import __version__
    console.print(f"Cold Outbound Dream Team v{__version__}")


if __name__ == "__main__":
    app()

