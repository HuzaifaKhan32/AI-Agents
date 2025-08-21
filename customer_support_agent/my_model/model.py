from agents import OpenAIChatCompletionsModel
from my_client.client import client
from MY_CONFIG.gemini_config import model_name

model = OpenAIChatCompletionsModel(model=model_name, openai_client=client)