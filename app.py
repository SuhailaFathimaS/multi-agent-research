import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

load_dotenv()

from graph.workflow import app

console = Console()


async def main():
    console.print(Panel.fit(
        "[bold cyan]Multi-Agent Competitive Research Assistant[/bold cyan]\n"
        "[dim]Powered by LangGraph + LangChain + Tavily[/dim]",
        border_style="cyan"
    ))

    company = input("\nEnter company name to analyze: ").strip()
    if not company:
        company = "Anthropic"

    console.print(f"\n[bold green]Analyzing:[/bold green] {company}")
    console.print("[dim]Running: Planner → Search → Research → Summarizer → Writer → Critic[/dim]\n")

    initial_state = {
        "company_name": company,
        "user_query": f"Analyze {company} competitive landscape",
        "research_plan": [],
        "search_queries": [],
        "raw_search_results": [],
        "extracted_findings": [],
        "summaries": [],
        "competitor_analysis": "",
        "draft_report": "",
        "critique": {},
        "revision_needed": False,
        "iteration_count": 0,
        "final_report": "",
        "reasoning_trace": [],
        "errors": [],
    }

    config = {
        "configurable": {
            "thread_id": company.lower().replace(" ", "_"),
        }
    }

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        task = progress.add_task(f"Researching {company}...", total=None)
        result = await app.ainvoke(initial_state, config=config)

    # Print reasoning trace
    console.print("\n[bold yellow]--- Reasoning Trace ---[/bold yellow]")
    for trace in result.get("reasoning_trace", []):
        console.print(f"[dim]{trace}[/dim]")

    # Print critique
    critique = result.get("critique", {})
    if critique:
        console.print(f"\n[bold yellow]--- Final Critique Score: {critique.get('score', 'N/A')}/10 ---[/bold yellow]")

    # Print final report
    console.print("\n" + "=" * 80)
    console.print(Markdown(result["final_report"]))
    console.print("=" * 80)

    # Save report
    report_path = f"{company.lower().replace(' ', '_')}_report.md"
    with open(report_path, "w") as f:
        f.write(result["final_report"])
    console.print(f"\n[bold green]Report saved to:[/bold green] {report_path}")


if __name__ == "__main__":
    asyncio.run(main())
