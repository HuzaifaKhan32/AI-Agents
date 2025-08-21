from agents import InputGuardrailTripwireTriggered, OutputGuardrailTripwireTriggered, Runner, set_tracing_disabled
import asyncio
from my_agents.triage_agent import triage_agent


customer_service_context = [
    {
        "topic": "shipping",
        "question": "How long does shipping take?",
        "answer": "Shipping usually takes 2–3 business days for local orders, and 5–7 business days for international orders."
    },
    {
        "topic": "refund",
        "question": "How long does a refund take?",
        "answer": "Refunds are processed within 5–7 business days after approval."
    },
    {
        "topic": "cancellation",
        "question": "Can I cancel my order?",
        "answer": "You can cancel your order within 24 hours of placing it. After that, cancellation might not be possible if it’s already shipped."
    },
    {
        "topic": "payment",
        "question": "What payment methods are accepted?",
        "answer": "We accept credit/debit cards, PayPal, and bank transfers."
    },
    {
        "topic": "support_hours",
        "question": "What are customer support hours?",
        "answer": "Our support team is available 9 AM – 6 PM, Monday to Saturday."
    }
]


set_tracing_disabled(disabled=True)
async def main():
    try:
        user_input = input("Enter Your Question: ")
        result = await Runner.run(
           triage_agent,
           user_input,
           context=customer_service_context 
        )
        print(result.final_output)
    except InputGuardrailTripwireTriggered:
        print(f"Tameez se baat kr be") 
    except OutputGuardrailTripwireTriggered:
        print("Agent Bhai Galat Baat nhi kro!")
    


asyncio.run(main())
