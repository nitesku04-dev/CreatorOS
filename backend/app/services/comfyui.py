import requests
import uuid
import time
from pathlib import Path

COMFY_URL = "http://127.0.0.1:8188"

OUTPUT_DIR = Path("../storage/images")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def queue_prompt(workflow):

    client_id = str(uuid.uuid4())

    payload = {
        "prompt": workflow,
        "client_id": client_id
    }

    response = requests.post(
        f"{COMFY_URL}/prompt",
        json=payload
    )

    print("COMFY RESPONSE:")
    print(response.text)

    data = response.json()

    if "prompt_id" not in data:
        raise Exception(data)

    return data["prompt_id"]


def wait_for_image(prompt_id):

    while True:

        history = requests.get(
            f"{COMFY_URL}/history/{prompt_id}"
        ).json()

        if prompt_id in history:

            outputs = history[prompt_id]["outputs"]

            for node in outputs.values():

                if "images" in node:

                    filename = node["images"][0]["filename"]

                    source = (
                        Path("../services/ComfyUI/output")
                        / filename
                    )

                    destination = OUTPUT_DIR / filename

                    destination.write_bytes(
                        source.read_bytes()
                    )

                    return str(destination)

        time.sleep(2)
