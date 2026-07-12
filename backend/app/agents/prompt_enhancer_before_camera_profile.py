from app.config.creator import QUALITY_PROMPT, SAFETY_PROMPT
from app.services.character_prompt import character_to_prompt
from app.services.config_loader import load_active_niche, load_generation


def enhance_prompt(scene_prompt: str, character=None):

    character_text = ""

    if character:
        character_text = character_to_prompt(character)


    niche = load_active_niche()

    niche_text = f"""
NICHE STYLE:

Category:
{niche["name"]}

Tone:
{niche["tone"]}

Visual Style:
{niche["visual_style"]}

Camera Style:
{niche["camera_style"]}

Environment:
{", ".join(niche["environment"])}

Wardrobe:
{niche["wardrobe"]}

Rules:
{", ".join(niche["rules"])}
"""


    generation = load_generation()

    generation_text = f"""
GENERATION RULES:

Preferred camera:
{", ".join(generation["camera"]["preferred"])}

Avoid:
{", ".join(generation["camera"]["avoid"])}

Composition:

Face priority:
{generation["composition"]["face_priority"]}

Natural posture:
{generation["composition"]["natural_posture"]}

Hands relaxed:
{generation["composition"]["hands_relaxed"]}

Avoid complex pose:
{generation["composition"]["avoid_complex_pose"]}
"""


    return f"""
{character_text}

{niche_text}

{generation_text}

SCENE:
{scene_prompt}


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
Premium commercial photography.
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
