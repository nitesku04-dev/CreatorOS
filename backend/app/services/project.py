from pathlib import Path
import uuid

BASE = Path("../storage/projects")
BASE.mkdir(parents=True, exist_ok=True)

def create_project(topic: str):
    pid = str(uuid.uuid4())[:8]
    folder = BASE / pid
    folder.mkdir(parents=True, exist_ok=True)

    (folder / "topic.txt").write_text(topic)

    return pid, folder
