from agents import OpenAIChatCompletionsModel

from my_client.clinet import client
from my_config.config import model_name

model = OpenAIChatCompletionsModel(model=model_name, openai_client=client)