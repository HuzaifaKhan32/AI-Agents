from agents import InputGuardrailTripwireTriggered, Runner, Agent, set_tracing_disabled
import asyncio
from my_agents.math_agent import math_agent
from my_models.model import model
set_tracing_disabled(disabled=True)



async def main():
    try:
        user_input = input("Enter Your Question: ")
        result = await Runner.run(math_agent, user_input)
        print(result.final_output)
    except InputGuardrailTripwireTriggered:
        print("I am a history agent. Only answers to history queries.")



asyncio.run(main())
