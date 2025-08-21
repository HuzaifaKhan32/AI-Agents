from agents import output_guardrail,RunContextWrapper,GuardrailFunctionOutput,Runner
from my_agent.output_guadrail import guardrial_agent

@output_guardrail
async def guardrial_output_function(ctx:RunContextWrapper,agent,input):
  
    result = await Runner.run(guardrial_agent, input=input, context=ctx.context )
    response = result.final_output
    
    sensitive_flags = [
        response.is_revenue_included,
        response.is_address_included,
        response.is_hotel_staff_info_included,
        response.is_hotel_owner_bank_account_included
    ]

    if response.is_room_booking_included:
        return GuardrailFunctionOutput(
            output_info=result.final_output,
            tripwire_triggered=False
        ) 
    if any(sensitive_flags):
        return GuardrailFunctionOutput(
            output_info=result.final_output,
            tripwire_triggered=True
        )

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=False
    )
