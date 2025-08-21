from agents import Agent
from guardrails.input_guardrails import check_input
from my_models.model import model



math_agent = Agent(name="Math Agent", instructions="You are a helpful math assistant. Solve math problems", model=model, input_guardrails=[check_input])
