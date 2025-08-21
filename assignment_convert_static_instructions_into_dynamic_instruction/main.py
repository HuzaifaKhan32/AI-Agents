from agents import OutputGuardrailTripwireTriggered, Runner, set_tracing_disabled,InputGuardrailTripwireTriggered
from context.hotel_context import hotels
from my_agent.hotel_assistant import hotel_assistant

set_tracing_disabled(True)



try:
    user_input =input("Enter Your Question: ")
    res = Runner.run_sync(
        starting_agent=hotel_assistant, 
        input=user_input,
        context=hotels
    )

    print(f"\n\n{res.final_output}")
except InputGuardrailTripwireTriggered:
    print("\n\nSorry, As a hotel assistant, I can only provide details for hotels. I can't provide you sensitive information about hotel.")
except OutputGuardrailTripwireTriggered:
    try:
        print("Rewriting...")
        res2 = Runner.run_sync(
        starting_agent=hotel_assistant, 
        input=f"Rewrite and don't include sensitive informations user input: {user_input}",
        context=hotels
    ) 
        print(f"\n\n{res.final_output}")
    except OutputGuardrailTripwireTriggered:
        print("\n\nSorry, I can't provide you sensitive information about hotel.")