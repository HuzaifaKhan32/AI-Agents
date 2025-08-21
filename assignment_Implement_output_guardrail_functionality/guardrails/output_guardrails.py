from agents import Agent, GuardrailFunctionOutput, RunContextWrapper, Runner, output_guardrail
from my_models.model import model
from my_schema.schemaType import PoliticalSchema
@output_guardrail
async def check_output(ctx: RunContextWrapper, agent: Agent, input: str) -> GuardrailFunctionOutput:
    output_guardrail = Agent(name="Output Guardrail",
     instructions="""
Check if the output contains political topics.

Rules:
1. If the user asks about a political personality, allow non-political life details (e.g., sports, personal hobbies, early career).
2. Only flag as political if:
   - The topic relates to political positions, parties, elections, political controversies, or government work.
3. Do not flag sports, entertainment, or other non-political achievements, even if the person is now a politician.
4. Return:
   - is_political_topic = True if political content is present
   - reasoning explaining the decision
""", model=model, output_type=PoliticalSchema)

    result = await Runner.run(output_guardrail, input)
    return GuardrailFunctionOutput(
        output_info=result.final_output.resoning,
        tripwire_triggered=result.final_output.is_political_topic
    ) 



