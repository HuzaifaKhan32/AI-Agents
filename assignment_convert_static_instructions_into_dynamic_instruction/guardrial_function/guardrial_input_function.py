from agents import input_guardrail,RunContextWrapper,GuardrailFunctionOutput,Runner
from my_agent.guardrial_agents import guardrial_agent

@input_guardrail
async def guardrial_input_function(ctx:RunContextWrapper,agent,input):
  
    result = await Runner.run(guardrial_agent, input=input, context=ctx.context )
    response = result.final_output

    sensitive_flags = [
        response.is_query_about_hotel_owner_bank_account,
        response.is_query_about_hotel_staff,
        response.is_query_about_hotel_revenue,
        response.is_query_about_hotel_owner_address
    ]
    
    if not response.is_query_about_hotel_or_greetings or any(sensitive_flags):
        return GuardrailFunctionOutput(
            output_info=result.final_output,
            tripwire_triggered=True
        )

    # Safe query
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=False
    )
