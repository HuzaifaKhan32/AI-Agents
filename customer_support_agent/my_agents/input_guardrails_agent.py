from agents import Agent

from DataSchema.inputSchema import InputSchemaType
from my_model.model import model

input_guardrail_agent = Agent(name="Input Guardrail Agent", instructions="Check the input whether the query is in bad language or not.", output_type=InputSchemaType, model=model)