from dotenv import load_dotenv
import os

load_dotenv()

# Force it so langchain-openai stops looking for OPENAI_API_KEY
key = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_API_KEY"] = key if key else ""

from langchain_openai import ChatOpenAI

def get_llm(temperature: float = 0.1):
    return ChatOpenAI(
        model="openrouter/auto",
        temperature=temperature,
        api_key=key,
        base_url="https://openrouter.ai/api/v1",
    )