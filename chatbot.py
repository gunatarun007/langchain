import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
model = init_chat_model(
    model="gemini-3.1-flash-lite",
    model_provider="google_genai",
)

response = model.invoke('Hey my name is Tarun. what about you?')


print(response.content[-1]["text"])
