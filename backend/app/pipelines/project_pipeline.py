import json
import shutil
from pathlib import Path

from app.agents.director_agent import create_plan
from app.agents.script_writer import generate_script
from app.agents.scene_planner import create_scenes
from app.agents.image_agent import generate_image
from app.agents.prompt_enhancer import enhance_prompt
from app.agents.character_agent import create_character
from app.services.manifest import save_manifest


def build_project(topic):

    plan = create_plan(topic)

    character = create_character(topic)

    script = generate_script(topic)

    folder = Path(script["folder"])

    (folder / "plan.json").write_text(
        json.dumps(plan, indent=2)
    )

    (folder / "character.json").write_text(
        json.dumps(character, indent=2)
    )

    scenes = create_scenes(script["script"])

    (folder / "scenes.json").write_text(
        json.dumps(scenes, indent=2)
    )

    image_dir = folder / "images"
    image_dir.mkdir(exist_ok=True)

    generated_images = []

    for scene in scenes:

        print(f"Generating scene {scene['scene']}...")

        prompt = enhance_prompt(
            scene["visual_prompt"],
            character
        )

        img = generate_image(prompt)

        dst = image_dir / f"scene_{scene['scene']:02d}.png"

        shutil.copy(img, dst)

        generated_images.append(str(dst))

    project = {
        "plan": plan,
        "script": script,
        "scenes": scenes,
        "images": generated_images
    }

    save_manifest(folder, project)

    return project
