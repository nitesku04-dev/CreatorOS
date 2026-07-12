from pathlib import Path

BASE = Path("storage/lora")


def avatar_prompt():

    return (BASE / "avatar_style.txt").read_text()


def avatar_negative():

    return (BASE / "avatar_negative.txt").read_text()
