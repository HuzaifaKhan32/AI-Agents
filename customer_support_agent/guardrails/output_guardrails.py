from agents import GuardrailFunctionOutput, RunContextWrapper, Runner, output_guardrail
from my_agents.output_guardrail_agent import output_guardrail_agent

@output_guardrail
async def check_output_guardrail(ctx: RunContextWrapper, agent, Agent, output: str) -> GuardrailFunctionOutput:
    result = await Runner.run(output_guardrail_agent, output)
    response = result.final_output
    return GuardrailFunctionOutput(
        output_info=response.reasoning,
        tripwire_triggered=any([
            response.is_agent_response_good,
            response.is_agent_response_in_good_language,
            response.is_agent_response_polite
        ])
    )
