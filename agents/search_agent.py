from langchain_core.prompts import ChatPromptTemplate
from prompts.search_prompt import SEARCH_PROMPT
from agents.llm import get_llm
from tools.tavily_tool import tavily_search
import asyncio

llm = get_llm(0.2)


async def generate_queries(company: str):
    return [
        f"{company} company overview 2024 2025",
        f"{company} competitors analysis",
        f"{company} pricing strategy",
        f"{company} funding news valuation",
        f"{company} AI strategy product roadmap",
        f"{company} customer reviews enterprise",
    ]


async def search_agent(state):
    company = state["company_name"]
    queries = await generate_queries(company)

    async def run_query(query: str):
        try:
            results = await tavily_search(query)
            return results
        except Exception as e:
            print(f"Search failed for '{query}': {e}")
            return []

    search_batches = await asyncio.gather(
        *[run_query(q) for q in queries],
        return_exceptions=True,
    )

    merged_results = []
    for batch in search_batches:
        if isinstance(batch, Exception):
            continue
        merged_results.extend(batch)

    deduped = {
        item["url"]: item
        for item in merged_results
        if "url" in item
    }

    reasoning = (
        f"[Search] Thought: Need comprehensive data on {company}.\n"
        f"Action: Ran {len(queries)} parallel Tavily searches.\n"
        f"Observation: Retrieved {len(deduped)} unique sources.\n"
        f"Reflection: Sufficient coverage for competitive analysis."
    )

    return {
        "search_queries": queries,
        "raw_search_results": list(deduped.values()),
        "reasoning_trace": state.get("reasoning_trace", []) + [reasoning],
    }
