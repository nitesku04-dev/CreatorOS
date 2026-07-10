from app.core.ollama import chat

SYSTEM_PROMPT = """
You are an AI visual director for faceless fitness videos.

Convert a scene description into an image generation prompt.

Rules:
- Photorealistic style.
- Faceless person.
- Fitness/lifestyle aesthetic.
- Cinematic lighting.
- Vertical video composition (9:16).
- No text.
- No logos.
- Return only the prompt.
"""

def create_visual_prompt(scene: str):
    return chat(f"{SYSTEM_PROMPT}\n\nScene:\n{scene}")
