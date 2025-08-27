from tavily import AsyncTavilyClient
from decouple import config

TAVILY_API_KEY = config("TAVILY_API_KEY")
tavily_client = AsyncTavilyClient(api_key=TAVILY_API_KEY)
