from agents import Agent

from guardrails.input_guardrails import check_input_guardrail
from my_agents.bot_agent import bot_agent
from my_agents.human_agent import human_agent
from my_model.model import model
from tools.order_tools import order_status

triage_agent = Agent(
    name="Triage Agent",
    instructions="""Delegate task based on queries.
    If the task is about FAQS, Order Related Query or other things like an agent can easily handle then delagate task to the bot_agent.
    If the task escalates then you should delegate task to the human_agent 
    """, model=model, handoffs=[bot_agent, human_agent], tools=[order_status], input_guardrails=[check_input_guardrail],
    output_guardrails=[])