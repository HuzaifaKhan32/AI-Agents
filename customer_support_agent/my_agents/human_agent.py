from agents import Agent
from my_model.model import model 

human_agent = Agent(name="Human Agent", instructions="You are a human support representative. Handle escalations and complex cases politely.", model=model)