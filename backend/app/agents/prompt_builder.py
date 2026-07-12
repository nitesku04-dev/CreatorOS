from app.config.creator import QUALITY_PROMPT, SAFETY_PROMPT

def build_prompt(scene):

    return f"""
SUBJECT:
Healthy athletic adult, 25-35 years old, realistic proportions, correct human anatomy, natural skin texture, wearing modern fitness clothing, premium lifestyle photography.

ACTION:
{scene["narration"]}

SCENE:
{scene["visual_prompt"]}

COMPOSITION:
Medium shot unless close-up is more appropriate.
Avoid hands unless absolutely necessary.
Natural body posture.
Face visible only if appropriate.
Keep anatomy realistic.

CAMERA:
35mm lens
Eye-level
Shallow depth of field
Professional commercial photography

LIGHTING:
Soft natural light
Golden hour
HDR
Cinematic lighting

STYLE:
Nike commercial
Apple advertisement
Netflix documentary
Photorealistic
Premium cinematic
Ultra detailed
Sharp focus

QUALITY:
{QUALITY_PROMPT}

SAFETY:
{SAFETY_PROMPT}
