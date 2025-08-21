from agents import Agent, GuardrailFunctionOutput, RunContextWrapper, Runner, input_guardrail

from my_models.model import model
from my_schema.schemaType import HistorySchema

@input_guardrail
async def check_input(ctx: RunContextWrapper, agents: Agent, input: str) -> GuardrailFunctionOutput:
    guardrail_agent = Agent(name="Input Validator", instructions="Check input is valid for history or not", model=model, output_type=HistorySchema)

    response = await Runner.run(guardrail_agent, input)
    return GuardrailFunctionOutput(
        output_info=response.final_output.resoning,
        tripwire_triggered=not response.final_output.is_math_query
    )
