import json
from pathlib import Path


BASE = Path("storage/config")
NICHE_DIR = Path("storage/niches")


def load_json(path):

    return json.loads(
        Path(path).read_text()
    )


def load_character():

    project = load_project()

    character_id = project.get(
        "active_character",
        "avatar_001"
    )

    return load_json(
        Path("storage/characters")
        / character_id
        / "character.json"
    )


def load_project():

    return load_json(
        BASE / "project.json"
    )


def load_active_niche():

    project = load_project()

    niche_name = project.get(
        "active_niche",
        "fitness_lifestyle"
    )

    return load_json(
        NICHE_DIR / f"{niche_name}.json"
    )


def load_generation():

    return load_json(
        BASE / "generation.json"
    )

CAMERA_DIR = Path("storage/cameras")


def load_active_camera():

    project = load_project()

    camera_name = project.get(
        "active_camera",
        "creator_portrait"
    )

    return load_json(
        CAMERA_DIR / f"{camera_name}.json"
    )
def load_active_camera():

    project = load_project()

    camera_name = project.get(
        "active_camera",
        "creator_portrait"
    )

    return load_json(
        Path("storage/cameras")
        / f"{camera_name}.json"
    )


def load_lora():

    return load_json(
        BASE / "lora.json"
    )


def load_reference_image():

    return load_json(
        BASE / "reference_image.json"
    )


def load_model():

    return load_json(
        BASE / "model.json"
    )


def load_workflow():

    return load_json(
        BASE / "workflow.json"
    )
