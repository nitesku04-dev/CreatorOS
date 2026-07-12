import json
import random
from pathlib import Path

from app.agents.negative_prompt import NEGATIVE_PROMPT
from app.services.comfyui import queue_prompt, wait_for_image
from app.services.config_loader import load_workflow

workflow_cfg = load_workflow()
WORKFLOW = Path(
    "app/workflows"
) / f"{workflow_cfg['active_workflow']}.json"


def generate_image(prompt: str):

    workflow = json.loads(WORKFLOW.read_text())

    workflow["2"]["inputs"]["text"] = prompt
    workflow["3"]["inputs"]["text"] = NEGATIVE_PROMPT
    workflow["5"]["inputs"]["seed"] = random.randint(0, 2**32 - 1)

    prompt_id = queue_prompt(workflow)

    return wait_for_image(prompt_id)
