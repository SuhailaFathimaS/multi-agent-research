from langchain_core.prompts import ChatPromptTemplate
from prompts.writer_prompt import WRITER_PROMPT
from agents.llm import get_llm

llm = get_llm(0.2)


async def writer_agent(state):
    summary = "\n\n".join(state["summaries"])
    critique = state.get("critique")
    iteration = state.get("iteration_count", 0)

    revision_context = ""
    if critique and isinstance(critique, dict) and iteration > 0:
        revision_context = (
            f"\n\nPrevious Critique (Score: {critique.get('score', 'N/A')}/10):\n"
            f"Weaknesses: {', '.join(critique.get('weaknesses', []))}\n"
            f"Missing: {', '.join(critique.get('missing_sections', []))}\n"
            f"Instructions: {critique.get('improvement_instructions', '')}"
        )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", WRITER_PROMPT),
            (
                "human",
                "Generate a competitive intelligence report for: {company}\n\n"
                "Research Summary:\n{summary}"
                "{revision_context}",
            ),
        ]
    )

    chain = prompt | llm
    response = await chain.ainvoke(
        {
            "company": state["company_name"],
            "summary": summary[:6000],
            "revision_context": revision_context,
        }
    )

    return {
        "draft_report": response.content,
        "reasoning_trace": state.get("reasoning_trace", [])
        + [f"[Writer] Generated report draft (iteration {iteration + 1})."],
    }
