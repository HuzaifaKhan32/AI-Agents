from agents import Agent
from dynamic_instructions.hotel_instructions import dynamic_instructions
from guardrial_function.guardrail_output_function import guardrial_output_function
from my_config.gemini_confg import MODEL
from guardrial_function.guardrial_input_function import guardrial_input_function

hotel_assistant = Agent(
    name="Hotel Customer care",
    instructions=dynamic_instructions,
    model=MODEL,
    input_guardrails=[guardrial_input_function],
    output_guardrails=[guardrial_output_function]
)
