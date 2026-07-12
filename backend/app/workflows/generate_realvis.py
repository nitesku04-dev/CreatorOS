import json
from pathlib import Path

from app.config.creator import *

workflow = {
    "1": {
        "class_type": "CheckpointLoaderSimple",
        "inputs": {
            "ckpt_name": MODEL_NAME
        }
    },
    "2": {
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": "",
            "clip": ["1", 1]
        }
    },
    "3": {
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": "",
            "clip": ["1", 1]
        }
    },
    "4": {
        "class_type": "EmptyLatentImage",
        "inputs": {
            "width": IMAGE_WIDTH,
            "height": IMAGE_HEIGHT,
            "batch_size": 1
        }
    },
    "5": {
        "class_type": "KSampler",
        "inputs": {
            "seed": 0,
            "steps": STEPS,
            "cfg": CFG,
            "sampler_name": SAMPLER,
            "scheduler": SCHEDULER,
            "denoise": 1,
            "model": ["1", 0],
            "positive": ["2", 0],
            "negative": ["3", 0],
            "latent_image": ["4", 0]
        }
    },
    "6": {
        "class_type": "VAEDecode",
        "inputs": {
            "samples": ["5", 0],
            "vae": ["1", 2]
        }
    },
    "7": {
        "class_type": "SaveImage",
        "inputs": {
            "filename_prefix": OUTPUT_PREFIX,
            "images": ["6", 0]
        }
    }
}

Path("app/workflows/realvisxl.json").write_text(
    json.dumps(workflow, indent=2)
)

print("Workflow regenerated.")
