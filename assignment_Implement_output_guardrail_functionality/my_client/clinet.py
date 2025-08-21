from openai import AsyncOpenAI

from my_config.config import api_key, base_url

client = AsyncOpenAI(api_key=api_key, base_url=base_url)