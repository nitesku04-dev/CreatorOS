def character_to_prompt(character):

    identity = character["identity"]
    face = character.get("face", {})
    hair = character.get("hair", {})
    skin = character.get("skin", {})
    body = character.get("body", {})
    clothing = character["clothing"]

    return f"""
CHARACTER REFERENCE:

This is the same person in every scene.

IDENTITY:

Age:
{identity.get("age")}

Gender:
{identity.get("gender")}

Height:
{identity.get("height")}

Body type:
{identity.get("body_type")}

Body proportions:
{identity.get("body_proportions")}


FACE IDENTITY:

Face shape:
{face.get("face_shape")}

Eyes:
{face.get("eyes")}

Expression:
{face.get("expression")}

Facial features:
{face.get("features")}


HAIR:

Color:
{hair.get("color")}

Length:
{hair.get("length")}

Style:
{hair.get("style")}


SKIN:

Tone:
{skin.get("tone")}

Texture:
{skin.get("texture")}

Appearance:
{skin.get("appearance")}


BODY PROPORTIONS:

Shoulders:
{body.get("shoulders")}

Torso:
{body.get("torso")}

Legs:
{body.get("legs")}

Silhouette:
{body.get("silhouette")}


CLOTHING:

Style:
{clothing.get("style")}

Top:
{clothing.get("top")}

Bottom:
{clothing.get("bottom")}

Shoes:
{clothing.get("shoes")}


IDENTITY RULES:

Same face.
Same hairstyle.
Same body proportions.
Same clothing.
Natural human anatomy.
Realistic posture.
No exaggerated features.
"""
