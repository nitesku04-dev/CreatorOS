from app.core.ollama import chat_json

SYSTEM = """
You are an Emmy-winning director for viral short-form videos.

Return ONLY valid JSON.

{
  "platform":"Instagram Reels",
  "duration_seconds":45,
  "hook":"",
  "audience":"",
  "tone":"",
  "visual_style":"",
  "camera_style":"",
  "music_style":"",
  "color_grade":"",
  "scene_count":6,
  "cta":""
}

Rules:
- Strong scroll-stopping hook.
- Audience must be specific.
- Cinematic visual style.
- Realistic camera movements.
- Premium commercial quality.
- Concise CTA.
"""

def create_plan(topic: str):

    return chat_json(
        f"""
{SYSTEM}

Topic:
{topic}
"""
    )
