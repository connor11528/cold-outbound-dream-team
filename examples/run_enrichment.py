"""
Example script demonstrating the Cold Outbound Dream Team enrichment workflow.

This script shows how to:
1. Analyze a CSV file
2. Run the enrichment workflow
3. Access the results

Usage:
    python examples/run_enrichment.py
"""

from pathlib import Path

from rich.console import Console
from rich.panel import Panel

from src.crews.outbound_crew import OutboundCrew
from src.utils.csv_handler import analyze_csv_columns

console = Console()


def main():
    """Run the example enrichment workflow."""
    
    # Path to sample data
    sample_csv = Path(__file__).parent.parent / "data" / "input" / "sample_leads.csv"
    
    if not sample_csv.exists():
        console.print("[red]Sample CSV not found. Please create data/input/sample_leads.csv[/red]")
        return
    
    console.print(Panel.fit(
        "[bold blue]Cold Outbound Dream Team[/bold blue]\n"
        "[dim]Example Enrichment Workflow[/dim]",
        border_style="blue",
    ))
    
    # Step 1: Analyze the CSV
    console.print("\n[bold]Step 1: Analyzing CSV[/bold]")
    analysis = analyze_csv_columns(sample_csv)
    
    console.print(f"  Total leads: {analysis.total_rows}")
    console.print(f"  Missing emails: {analysis.missing_emails_count}")
    console.print(f"  Recommendations:")
    for rec in analysis.enrichment_recommendations:
        console.print(f"    - {rec}")
    
    # Step 2: Initialize the crew
    console.print("\n[bold]Step 2: Initializing the Dream Team[/bold]")
    
    try:
        crew = OutboundCrew()
        console.print("  [green]✓[/green] Supervisor Agent ready")
        console.print("  [green]✓[/green] LeadMagic Agent ready")
        console.print("  [green]✓[/green] Instantly Agent ready")
        console.print("  [green]✓[/green] Firecrawl Agent ready")
    except Exception as e:
        console.print(f"  [red]✗[/red] Error initializing crew: {e}")
        console.print("\n[yellow]Make sure your .env file is configured with API keys[/yellow]")
        return
    
    # Step 3: Run enrichment
    console.print("\n[bold]Step 3: Running Enrichment[/bold]")
    console.print("  This would normally call the APIs. For demo, showing workflow only.")
    
    # In a real scenario, you would run:
    # result = crew.run_enrichment(
    #     csv_path=sample_csv,
    #     enrich_emails=True,
    #     validate_emails=True,
    #     scrape_websites=True,
    # )
    
    console.print("\n[bold green]Workflow Complete![/bold green]")
    console.print("\nTo run actual enrichment with API calls:")
    console.print("  [cyan]python -m src.main enrich data/input/sample_leads.csv[/cyan]")


if __name__ == "__main__":
    main()

