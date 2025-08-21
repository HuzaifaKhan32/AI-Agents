from agents import OutputGuardrailTripwireTriggered, Runner, set_tracing_disabled
import asyncio
from my_agents.general_agent import general_agent

set_tracing_disabled(disabled=True)



async def main():
    try:
        # Taking user input
        user_input = input("Enter Your Question: ")
        # Generate the answer using Runner. 
        result = await Runner.run(general_agent, user_input)
        # print final output on the terminal
        print(result.final_output)
        # If tripwires trigered except OutputGuardrailTripwireTriggered will handle. 
    except OutputGuardrailTripwireTriggered:
        try:
            # Again pass the user input to the agent with some additional instructions
            # Message for the user
            print("\nRewriting...\n")
            # Again running the agent 
            result = await Runner.run(general_agent, f"Rewrite your previous response so it contains no political topics or references to political figures. Only describe their non-political life.: {user_input}")
            print(result.final_output)
        except OutputGuardrailTripwireTriggered:
            # if LLM can't rewrite and detect political topic again it will print a message:
            print("I can't provide you the information regarding political topics.")



asyncio.run(main())
