from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from graph.state import ResearchState
from graph.routing import critique_router
from agents.orchestrator import orchestrator_agent
from agents.search_agent import search_agent
from agents.research_agent import research_agent
from agents.summarizer_agent import summarizer_agent
from agents.writer_agent import writer_agent
from agents.critic_agent import critic_agent

memory = MemorySaver()


def finalize_node(state):
    return {
        "final_report": state["draft_report"],
    }


workflow = StateGraph(ResearchState)

workflow.add_node("planner_node", orchestrator_agent)
workflow.add_node("search_node", search_agent)
workflow.add_node("research_node", research_agent)
workflow.add_node("summarizer_node", summarizer_agent)
workflow.add_node("writer_node", writer_agent)
workflow.add_node("critic_node", critic_agent)
workflow.add_node("finalize_node", finalize_node)

workflow.set_entry_point("planner_node")
workflow.add_edge("planner_node", "search_node")
workflow.add_edge("search_node", "research_node")
workflow.add_edge("research_node", "summarizer_node")
workflow.add_edge("summarizer_node", "writer_node")
workflow.add_edge("writer_node", "critic_node")
workflow.add_conditional_edges(
    "critic_node",
    critique_router,
    {
        "writer_node": "writer_node",
        "finalize_node": "finalize_node",
    },
)
workflow.add_edge("finalize_node", END)

app = workflow.compile(checkpointer=memory)
