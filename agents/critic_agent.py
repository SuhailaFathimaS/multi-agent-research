from langchain_core.prompts import ChatPromptTemplate
from prompts.critic_prompt import CRITIC_PROMPT
from agents.llm import get_llm
from pydantic import BaseModel
from typing import List

llm = get_llm(0)


class Critique(BaseModel):
    score: int
    missing_sections: List[str]
    weaknesses: List[str]
    revision_needed: bool
    improvement_instructions: str


async def critic_agent(state):
    report = state["draft_report"]

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", CRITIC_PROMPT),
            (
                "human",
                "Review this competitive intelligence report:\n\n{report}",
            ),
        ]
    )

    structured_llm = llm.with_structured_output(Critique)
    chain = prompt | structured_llm

    try:
        response = await chain.ainvoke({"report": report[:6000]})
        critique_dict = response.model_dump()
        revision = response.revision_needed
    except Exception as e:
        print(f"[Critic] Structured output failed: {e}. Defaulting to no revision.")
        critique_dict = {
            "score": 7,
            "missing_sections": [],
            "weaknesses": ["Could not parse critique"],
            "revision_needed": False,
            "improvement_instructions": "",
        }
        revision = False

    return {
        "critique": critique_dict,
        "revision_needed": revision,
        "iteration_count": state.get("iteration_count", 0) + 1,
        "reasoning_trace": state.get("reasoning_trace", [])
        + [f"[Critic] Score: {critique_dict.get('score')}/10 | Revision needed: {revision}"],
    }
