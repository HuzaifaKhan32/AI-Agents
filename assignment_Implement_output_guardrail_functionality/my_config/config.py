from dotenv import load_dotenv, find_dotenv
import os

load_dotenv(find_dotenv(), override=True)

api_key = os.getenv("GEMINI_API_KEY") 
base_url = os.getenv("GEMINI_BASE_URL") 
model_name = os.getenv("GEMINI_MODEL_NAME")