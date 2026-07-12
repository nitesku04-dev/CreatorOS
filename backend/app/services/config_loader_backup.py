import json
from pathlib import Path


BASE = Path("storage/config")
NICHE_DIR = Path("storage/niches")


def load_character():

    path = BASE / "character.json"

    return json.loads(
        path.read_text()
    )


def load_niche(name="fitness_lifestyle"):

    path = NICHE_DIR / f"{name}.json"

    return json.loads(
        path.read_text()
    )
