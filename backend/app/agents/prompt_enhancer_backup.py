from app.config.creator import QUALITY_PROMPT, SAFETY_PROMPT
from app.services.character_prompt import character_to_prompt


def enhance_prompt(scene_prompt: str, character=None):

    character_text = ""

    if character:
        character_text = character_to_prompt(character)

    return f"""
{character_text}\n{scene_prompt}

CAMERA:
Professional 35mm photography.
Three-quarter body lifestyle photograph.
Eye level camera.
Natural documentary composition.
Person occupying 45 percent of frame.
Real-world photography proportions.
Shallow depth of field.

LIGHTING:
Golden hour.
Soft natural light.
Cinematic shadows.

ANATOMY:
Realistic human proportions.
Normal body length.
Natural head-to-body ratio.
Average realistic human proportions.
No elongated body.
No stretched limbs.
No unrealistic torso length.
No fashion model proportions.
Relaxed everyday posture.
Hands relaxed and natural.

STYLE:
Premium wellness commercial.
Luxury lifestyle photography.
Photorealistic.
Ultra detailed.
Natural skin texture.
Realistic human anatomy.
Vertical 9:16.

QUALITY:
{QUALITY_PROMPT}

SAFETY:
{SAFETY_PROMPT}
""".strip()
