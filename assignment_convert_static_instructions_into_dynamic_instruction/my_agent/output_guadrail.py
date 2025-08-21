from agents import Agent
from my_config.gemini_confg import MODEL
from data_schema.outputSchema import OutputSchema

guardrial_agent = Agent(
    name="Output Guradrial Agent for Hotels",
    instructions="Check outputs",
    model=MODEL,
    output_type=OutputSchema
)