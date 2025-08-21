from agents import Agent

from DataSchema.outputSchema import OutputSchemaType
from my_model.model import model

output_guardrail_agent = Agent(name="Output Guardrail Agent", instructions="Check the agent response whether the response is in bad language or not. Also, check the response is in polite language or not.", output_type=OutputSchemaType, model=model)