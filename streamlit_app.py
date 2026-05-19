import streamlit as st
import asyncio
from dotenv import load_dotenv
import nest_asyncio
nest_asyncio.apply()

load_dotenv()

from graph.workflow import app

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔍",
    layout="wide",
)

st.title("🔍 Multi-Agent Competitive Research Assistant")
st.caption("Powered by LangGraph • LangChain • Tavily • GPT-4")

with st.sidebar:
    st.header("About")
    st.markdown("""
    **Architecture:**
    - 🎯 Orchestrator Agent
    - 🔎 Search Agent (Tavily)
    - 🧠 Research Agent
    - 📋 Summarizer Agent
    - ✍️ Writer Agent
    - 🔍 Critic Agent (Self-Reflection)
    
    **Features:**
    - ReAct reasoning loops
    - Self-reflection + revision cycles
    - Async parallel search
    - LangGraph orchestration
    - LangSmith observability
    """)

company = st.text_input("Enter Company Name", placeholder="e.g. Anthropic, Notion, Stripe")

if st.button("🚀 Analyze", type="primary") and company:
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

    with st.spinner(f"Researching {company}... This takes 1-2 minutes."):
        loop = asyncio.new_event_loop()
        result = loop.run_until_complete(app.ainvoke(initial_state, config=config))

    # Reasoning trace
    with st.expander("🧠 Reasoning Trace", expanded=False):
        for trace in result.get("reasoning_trace", []):
            st.text(trace)

    # Critique score
    critique = result.get("critique", {})
    if critique:
        score = critique.get("score", "N/A")
        col1, col2, col3 = st.columns(3)
        col1.metric("Critique Score", f"{score}/10")
        col2.metric("Iterations", result.get("iteration_count", 1))
        col3.metric("Sources Found", len(result.get("raw_search_results", [])))

    # Final report
    st.divider()
    st.markdown(result["final_report"])

    # Download button
    st.download_button(
        "📥 Download Report",
        data=result["final_report"],
        file_name=f"{company.lower().replace(' ', '_')}_report.md",
        mime="text/markdown",
    )
