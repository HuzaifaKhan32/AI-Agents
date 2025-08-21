from agents import Agent
from guardrails.output_guardrails import check_output
from my_models.model import model


general_agent = Agent(name="Math Agent", instructions="You are a helpful AI assistant.", model=model, output_guardrails=[check_output])
