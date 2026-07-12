from app.agents.negative_prompt import NEGATIVE_PROMPT
from app.services.comfyui import queue_prompt, wait_for_image
from app.services.config_loader import load_generation

from app.workflow_builder.builder import WorkflowBuilder


def generate_image(prompt: str):

    generation = load_generation()

    workflow = (
        WorkflowBuilder()
        .checkpoint("RealVisXL_V5.0_fp16.safetensors")
        .positive(prompt)
        .negative(NEGATIVE_PROMPT)
        .seed(generation["seed"])
        .steps(30)
        .cfg(7)
        .sampler("dpmpp_2m")
        .scheduler("karras")
        .build()
    )

    prompt_id = queue_prompt(workflow)

    return wait_for_image(prompt_id)
