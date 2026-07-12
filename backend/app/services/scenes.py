import json
from pathlib import Path

def save_scenes(folder, scenes):

    path = Path(folder) / "scenes.json"

    path.write_text(
        json.dumps(
            scenes,
            indent=2
        )
    )

    return path
