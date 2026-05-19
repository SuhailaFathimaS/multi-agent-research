# Multi-Agent Competitive Research Assistant

Production-grade autonomous competitive intelligence system built with LangGraph.

## Architecture

```
User
 ↓
Orchestrator Agent
 ├── Search Agent (Tavily, async parallel)
 ├── Research Agent (ReAct reasoning)
 ├── Summarizer Agent
 ├── Writer Agent
 └── Critic Agent
      ↓
  Reflection Router
  ├── Revise (→ Writer)
  └── Finish
```

## Features

- ✅ Multi-agent hierarchical orchestration
- ✅ ReAct reasoning loops
- ✅ Self-reflection + revision cycles (up to 3x)
- ✅ Tavily async parallel web search
- ✅ LangSmith observability
- ✅ Async execution (asyncio.gather)
- ✅ Structured state management (TypedDict)
- ✅ LangGraph checkpointing (MemorySaver)
- ✅ Retry handling (tenacity)
- ✅ Streamlit UI + FastAPI ready

## Setup

### 1. Clone and Install

```bash
git clone <repo>
cd multi-agent-research
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env and add your API keys
```

Required keys:
- `OPENAI_API_KEY` — from platform.openai.com
- `TAVILY_API_KEY` — from tavily.com (free tier available)
- `LANGCHAIN_API_KEY` — from smith.langchain.com (optional, for tracing)

### 3. Run CLI

```bash
python app.py
```

### 4. Run Streamlit UI

```bash
streamlit run streamlit_app.py
```

### 5. Run Tests

```bash
pytest tests/
```

## Example Query

```
Enter company name: Anthropic
```

Output: Full competitive intelligence report with Executive Summary, SWOT Analysis, Competitor Comparison, Strategic Insights.

## Tech Stack

| Tool | Purpose |
|------|---------|
| LangGraph | Agent orchestration + state machine |
| LangChain | LLM abstraction + prompt templates |
| Tavily | Real-time web search |
| OpenAI GPT-4o | Reasoning + generation |
| LangSmith | Observability + tracing |
| Pydantic | Structured outputs |
| asyncio | Parallel execution |
| tenacity | Retry handling |
| Streamlit | Frontend UI |
| FastAPI | API layer |

## Report Structure

- Executive Summary
- Company Overview
- Product Analysis
- Market Positioning
- Competitor Comparison
- SWOT Analysis
- Strategic Insights
- Risks & Opportunities
- Conclusion

## Resume Bullet

> Built a hierarchical multi-agent research system using LangGraph with ReAct reasoning, self-reflection loops, and autonomous delegation, integrated with Tavily Search API and LangSmith observability to generate McKinsey-style competitive intelligence reports autonomously.
