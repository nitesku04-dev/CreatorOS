import json
from pathlib import Path


def save_manifest(folder, project):

    folder = Path(folder)

    manifest = {
        "project_id": project.get("project_id"),
        "topic": project.get("topic"),

        "plan": project.get("plan", "plan.json"),
        "research": project.get("research", "research.txt"),
        "script": project.get("script", "script.txt"),
        "scenes": project.get("scenes", "scenes.json"),

        "images": project.get("images", [])
    }

    (folder / "manifest.json").write_text(
        json.dumps(manifest, indent=2)
    )
