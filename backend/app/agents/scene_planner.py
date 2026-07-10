from app.core.ollama import chat

SYSTEM_PROMPT = """
You are a professional AI video director.

Convert the script into exactly 6 video scenes.

Rules:
- Return ONLY valid JSON.
- No markdown.
- No ``` blocks.
- Every scene must contain narration.
- Visuals must be AI image generation prompts.
- No text overlays.
- No logos.
- Faceless lifestyle fitness style.

Format:

[
 {
  "scene": 1,
  "duration_seconds": 7,
  "narration": "spoken line",
  "visual_prompt": "detailed AI image prompt"
 }
]
"""

def create_scenes(script: str):
    return chat(f"{SYSTEM_PROMPT}\n\nScript:\n{script}")
