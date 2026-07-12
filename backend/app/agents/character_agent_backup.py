from app.core.ollama import chat_json


SYSTEM_PROMPT = """
You are a professional character designer for cinematic advertisements.

Return ONLY valid JSON.

Create one consistent character.

Schema:

{
  "character_id":"",
  "identity":{
    "age":"",
    "gender":"",
    "body_type":""
  },
  "appearance":{
    "hair":"",
    "face":"",
    "skin_texture":""
  },
  "clothing":{
    "top":"",
    "bottom":"",
    "shoes":""
  },
  "visual_anchor":""
}

Rules:

- Character must be realistic.
- Fully clothed.
- Premium commercial style.
- Same identity across all scenes.
- Avoid exaggerated features.
- Avoid revealing clothing.
- No sports bras.
- No crop tops.
- No lingerie.
- No underwear.
- No yoga clothing.
- No exposed midriff.
- Use normal athletic clothing.
- Avoid complex poses.
"""

def create_character(topic: str):

    character = chat_json(
        f"""
{SYSTEM_PROMPT}

Topic:
{topic}
"""
    )

    character["clothing"] = {
        "top": "dark blue full sleeve athletic jacket",
        "bottom": "black full length walking pants",
        "shoes": "white walking shoes"
    }

    character["identity"]["age"] = "30"
    character["identity"]["body_type"] = "average healthy adult build with realistic human proportions"

    return character
