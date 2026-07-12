import json
from pathlib import Path


def save_manifest(folder, project):

    folder = Path(folder)

    manifest = {
        "plan": "plan.json",
        "research": "research.txt",
        "script": "script.txt",
        "scenes": "scenes.json",
        "images": project["images"]
    }

    (folder / "manifest.json").write_text(
        json.dumps(manifest, indent=2)
    )
