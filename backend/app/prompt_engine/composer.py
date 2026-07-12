import json
from pathlib import Path

BASE = Path("storage/prompt_blocks")


class PromptComposer:

    def __init__(self):
        self.parts = []

    def add_block(self, name):

        path = BASE / f"{name}.json"

        if not path.exists():
            return

        block = json.loads(path.read_text())

        for value in block.values():

            if isinstance(value, list):
                self.parts.extend(value)

    def add_text(self, text):

        if text:
            self.parts.append(text.strip())

    def compose(self):

        return ", ".join(
            x.strip()
            for x in self.parts
            if x and x.strip()
        )
