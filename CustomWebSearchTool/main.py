import asyncio
from agents import Runner, set_tracing_disabled
from my_agent.agent import agent

set_tracing_disabled(True)

async def main():
    runner = Runner()
    while True:
        user_input = input("Ask your Question ('quit' to exit): ")
        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        result = await runner.run(agent, user_input)
        print("\nSEARCHING...:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
