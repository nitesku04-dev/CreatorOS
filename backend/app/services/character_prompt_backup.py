def character_to_prompt(character):

    return f"""
CHARACTER REFERENCE:

Same person in every scene.

Age:
{character["identity"]["age"]}

Gender:
{character["identity"]["gender"]}

Body:
{character["identity"]["body_type"]}

Appearance:
{character["appearance"]["hair"]},
{character["appearance"]["face"]}

Clothing:
{character["clothing"]["top"]},
{character["clothing"]["bottom"]},
{character["clothing"]["shoes"]}

Maintain identical identity and clothing.
"""
