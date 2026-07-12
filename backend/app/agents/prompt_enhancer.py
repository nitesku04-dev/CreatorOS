from app.prompt_engine.composer import PromptComposer

from app.services.character_prompt import character_to_prompt
from app.services.config_loader import (
    load_active_niche,
    load_active_camera
)

from app.config.creator import SAFETY_PROMPT


def enhance_prompt(scene_prompt, character=None):

    composer = PromptComposer()

    # Quality / Camera / Style blocks
    composer.add_block("creator_portrait")

    # Character
    if character:
        composer.add_text(
            character_to_prompt(character)
        )

    # Niche
    niche = load_active_niche()

    composer.add_text(
        f"""
{niche["name"]},
{niche["visual_style"]},
{niche["tone"]},
{niche["wardrobe"]}
"""
    )

    # Camera
    camera = load_active_camera()

    composer.add_text(
        f"""
{camera["shot"]},
{camera["lens"]},
{camera["composition"]},
{camera["lighting"]}
"""
    )

    # Scene
    composer.add_text(scene_prompt)

    # Safety
    composer.add_text(SAFETY_PROMPT)

    return composer.compose()
