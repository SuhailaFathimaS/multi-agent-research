from langchain_core.prompts import ChatPromptTemplate
from agents.llm import get_llm
from prompts.orchestrator_prompt import ORCHESTRATOR_PROMPT

llm = get_llm(0.1)


async def orchestrator_agent(state):
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", ORCHESTRATOR_PROMPT),
            (
                "human",
                "Create a research plan for: {company}",
            ),
        ]
    )

    chain = prompt | llm
    response = await chain.ainvoke(
        {
            "company": state["company_name"],
        }
    )

    plan = [
        "Company Overview",
        "Products and Services",
        "Competitive Landscape",
        "Pricing Analysis",
        "SWOT Analysis",
        "Strategic Positioning",
        "Recent News and Funding",
    ]

    return {
        "research_plan": plan,
        "reasoning_trace": state.get("reasoning_trace", [])
        + [f"[Orchestrator] {response.content}"],
    }
