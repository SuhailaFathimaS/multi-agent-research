from tavily import TavilyClient
from dotenv import load_dotenv
from tools.retry import retry_strategy
import os

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@retry_strategy
async def tavily_search(query: str, max_results: int = 5):
    response = client.search(
        query=query,
        max_results=max_results,
        include_answer=True,
        search_depth="advanced",
    )
    return response.get("results", [])
