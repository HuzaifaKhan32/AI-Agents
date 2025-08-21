from openai import AsyncOpenAI

from MY_CONFIG.gemini_config import api_key, base_url

client = AsyncOpenAI(api_key=api_key, base_url=base_url)