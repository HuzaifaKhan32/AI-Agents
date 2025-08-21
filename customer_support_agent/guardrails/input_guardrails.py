from agents import Agent, GuardrailFunctionOutput, RunContextWrapper, Runner, input_guardrail

from my_agents.input_guardrails_agent import input_guardrail_agent

@input_guardrail
async def check_input_guardrail(ctx: RunContextWrapper, agent: Agent, input: str) -> GuardrailFunctionOutput:
        result = await Runner.run(input_guardrail_agent, input)
        response = result.final_output
        return GuardrailFunctionOutput(
            output_info=response.resoning,
            tripwire_triggered=any([response.is_bad_language, response.is_bad_words_used])
        )
