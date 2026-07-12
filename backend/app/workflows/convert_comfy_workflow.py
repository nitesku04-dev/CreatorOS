import json
from pathlib import Path


SOURCE = Path("app/workflows/creatoros_realvisxl_v3.json")
OUTPUT = Path("app/workflows/creatoros_realvisxl_v3_api.json")


def convert():

    data = json.loads(
        SOURCE.read_text()
    )

    api = {}

    for node in data["nodes"]:

        node_id = str(node["id"])

        api[node_id] = {
            "class_type": node["type"],
            "inputs": {}
        }

    # rebuild connections
    links = {}

    for link in data["links"]:
        link_id, source, source_slot, target, target_slot, _ = link

        links[(target, target_slot)] = [
            str(source),
            source_slot
        ]

    for node in data["nodes"]:

        node_id = str(node["id"])

        widgets = node.get(
            "widgets_values",
            []
        )

        if node["type"] == "CheckpointLoaderSimple":

            api[node_id]["inputs"]["ckpt_name"] = widgets[0]

        elif node["type"] == "CLIPTextEncode":

            api[node_id]["inputs"]["text"] = widgets[0]

        elif node["type"] == "EmptyLatentImage":

            api[node_id]["inputs"]["width"] = widgets[0]
            api[node_id]["inputs"]["height"] = widgets[1]
            api[node_id]["inputs"]["batch_size"] = widgets[2]

        elif node["type"] == "KSampler":

            api[node_id]["inputs"]["seed"] = widgets[0]
            api[node_id]["inputs"]["steps"] = widgets[1]
            api[node_id]["inputs"]["cfg"] = widgets[3]
            api[node_id]["inputs"]["sampler_name"] = widgets[4]
            api[node_id]["inputs"]["scheduler"] = widgets[5]
            api[node_id]["inputs"]["denoise"] = widgets[6]


    for node_id in api:

        for key in [
            "model",
            "clip",
            "positive",
            "negative",
            "latent_image",
            "samples",
            "vae",
            "images"
        ]:

            node_number = int(node_id)

            if (node_number, key) in links:
                api[node_id]["inputs"][key] = links[
                    (node_number, key)
                ]

    OUTPUT.write_text(
        json.dumps(
            api,
            indent=2
        )
    )

    print("Created:", OUTPUT)


convert()
