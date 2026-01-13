from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("SECRET_KEY")
)

MODEL_NAME = "meta-llama/Meta-Llama-3-8B-Instruct"
