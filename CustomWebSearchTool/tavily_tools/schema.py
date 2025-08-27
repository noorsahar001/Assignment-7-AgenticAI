from tavily import AsyncTavilyClient
from agents import function_tool
from decouple import config

TAVILY_API_KEY = config("TAVILY_API_KEY")
tavily_client = AsyncTavilyClient(api_key=TAVILY_API_KEY)

@function_tool()
async def search(query: str) -> str:
    print("[TOOL....] SEARCH QUERY:", query)
    response = await tavily_client.search(query)
    return response
