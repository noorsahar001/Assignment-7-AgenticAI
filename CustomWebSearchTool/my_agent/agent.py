from agents import Agent, ModelSettings
from my_config.gemini import llm_model
from tavily_tools.schema import search


agent: Agent = Agent(
    name="Search Agent",
    instructions="You are a Deep Search Agent! Answer queries using Tavily search results.",
    model=llm_model,
    tools=[search],
    model_settings=ModelSettings(
        tool_choice="auto"
    )
)
