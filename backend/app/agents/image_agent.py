import json
from pathlib import Path

from app.agents.negative_prompt import NEGATIVE_PROMPT
from app.services.comfyui import queue_prompt, wait_for_image


WORKFLOW = Path(
    "app/workflows/creatoros_realvisxl_v3_api.json"
)


def generate_image(prompt: str):

    workflow = json.loads(
        WORKFLOW.read_text()
    )

    # positive prompt
    workflow["4"]["inputs"]["text"] = prompt

    # negative prompt
    workflow["5"]["inputs"]["text"] = NEGATIVE_PROMPT

    # random seed
    import random
    workflow["7"]["inputs"]["seed"] = random.randint(
        0,
        2**32 - 1
    )

    prompt_id = queue_prompt(
        workflow
    )

    return wait_for_image(prompt_id)
