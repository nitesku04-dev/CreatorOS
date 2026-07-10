from ollama import Client
from app.config.settings import settings

client = Client(host=settings.OLLAMA_HOST)

def chat(prompt: str):
    response = client.chat(
        model=settings.OLLAMA_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
    )
    return response["message"]["content"]
