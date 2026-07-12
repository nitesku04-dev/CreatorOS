import json
import re

from ollama import Client
from app.config.settings import settings

client = Client(host=settings.OLLAMA_HOST)


def chat(prompt: str) -> str:
    response = client.chat(
        model=settings.OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
    )

    return response["message"]["content"].strip()


def chat_json(prompt: str):

    result = chat(prompt)

    result = re.sub(
        r"^```json\s*|\s*```$",
        "",
        result.strip(),
        flags=re.MULTILINE,
    )

    return json.loads(result)
