from agents import Agent, ModelSettings
from instructios.dynamic_instructions import dynamic_instructions
from my_model.model import model 


metadata = {
    "customer_id": "CUST_456",
    "session_id": "SESSION_789"
}


bot_agent = Agent(
    name="bot Agent", 
    instructions=dynamic_instructions, 
    model=model, 
    model_settings=ModelSettings(tool_choice="required", metadata=metadata)
)