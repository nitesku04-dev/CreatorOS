from app.core.ollama import chat_json

SYSTEM_PROMPT = """
You are a professional storyboard director for premium fitness advertisements.

Return ONLY valid JSON.

Return exactly 6 scenes.

IMPORTANT:
The visual_prompt field MUST be a STRING, not an object.

Schema:

[
  {
    "scene": 1,
    "duration_seconds": 7,
    "narration": "",
    "visual_prompt": ""
  }
]

CHARACTER:

Use the SAME character in every scene:

A 30-year-old athletic adult,
medium build,
healthy appearance,
wearing dark blue modern fitness clothing,
fully clothed,
realistic face,
natural skin texture.

DO NOT change:
- age
- gender
- clothing
- body type

Allowed actions ONLY:

- walking outdoors
- standing confidently
- drinking water
- sitting on a park bench
- preparing healthy food
- looking at sunrise
- walking stairs
- light standing stretch

Forbidden:

- yoga
- handstand
- gym exercises
- weights
- bedroom
- sleeping
- dancing
- acrobatics
- complicated poses
- close-up hands
- hands on waist
- hands on hips
- arms crossed
- fashion poses
- posing for camera

Every visual_prompt must contain:

SUBJECT:
same character description

ACTION:
one allowed action

ENVIRONMENT:
clean outdoor wellness environment

CAMERA:
Prefer:
- back view
- side profile
- wide shot

Avoid:
- front-facing portrait
- close-up body shots

LIGHTING:
natural daylight or golden hour

STYLE:
photorealistic,
premium commercial photography,
cinematic,
realistic anatomy,
vertical 9:16

Avoid:
- multiple people
- nudity
- exposed skin
- unusual body positions
"""

def create_scenes(script: str):

    return chat_json(
        f"""
{SYSTEM_PROMPT}

Narration:

{script}
"""
    )
