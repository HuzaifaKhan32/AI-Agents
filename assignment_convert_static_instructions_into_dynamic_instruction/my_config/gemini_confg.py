from dotenv import load_dotenv, find_dotenv
from agents import AsyncOpenAI, OpenAIChatCompletionsModel
import os
load_dotenv(find_dotenv(), override=True)

key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("BASE_URL")
model_name = os.getenv("GEMINI_MODEL_NAME")

gemini_client = AsyncOpenAI(api_key=key,base_url=base_url)

MODEL = OpenAIChatCompletionsModel(model=model_name, openai_client=gemini_client)
