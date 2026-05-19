from langchain_core.prompts import ChatPromptTemplate
from agents.llm import get_llm

llm = get_llm(0.1)


async def summarizer_agent(state):
    findings = "\n\n".join(state["extracted_findings"])

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a strategic analyst. Summarize research findings into clear, "
                "structured strategic insights. Remove redundancy. Preserve key data points, "
                "competitor names, pricing, strengths, weaknesses, and market positioning.",
            ),
            (
                "human",
                "Research Findings:\n\n{findings}\n\n"
                "Produce a structured strategic summary.",
            ),
        ]
    )

    chain = prompt | llm
    response = await chain.ainvoke({"findings": findings[:8000]})

    return {
        "summaries": [response.content],
        "reasoning_trace": state.get("reasoning_trace", [])
        + ["[Summarizer] Compressed findings into strategic synthesis."],
    }
