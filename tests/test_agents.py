import pytest
import asyncio
from agents.search_agent import generate_queries


@pytest.mark.asyncio
async def test_query_generation():
    queries = await generate_queries("OpenAI")
    assert len(queries) > 0
    assert any("OpenAI" in q for q in queries)
    print(f"Generated {len(queries)} queries: {queries}")
