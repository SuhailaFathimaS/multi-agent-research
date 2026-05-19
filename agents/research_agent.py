from langchain_core.prompts import ChatPromptTemplate
from prompts.research_prompt import RESEARCH_PROMPT
from agents.llm import get_llm
import asyncio

llm = get_llm(0.1)


async def analyze_single(result: dict) -> str:
    content = result.get("content", "")
    if not content or len(content) < 50:
        return None

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", RESEARCH_PROMPT),
            (
                "human",
                "Analyze this source and extract competitive intelligence:\n\n{content}",
            ),
        ]
    )

    chain = prompt | llm
    try:
        response = await chain.ainvoke({"content": content[:3000]})
        return f"SOURCE: {result.get('url', 'unknown')}\nFINDING:\n{response.content}"
    except Exception as e:
        return f"SOURCE: {result.get('url', 'unknown')}\nFINDING: [Error extracting insights: {e}]"


async def research_agent(state):
    results = state["raw_search_results"][:15]

    tasks = [analyze_single(r) for r in results]
    findings_raw = await asyncio.gather(*tasks, return_exceptions=True)

    findings = [
        f for f in findings_raw
        if f and not isinstance(f, Exception)
    ]

    return {
        "extracted_findings": findings,
        "reasoning_trace": state.get("reasoning_trace", [])
        + [f"[Research] Analyzed {len(findings)} sources for competitive intelligence."],
    }
