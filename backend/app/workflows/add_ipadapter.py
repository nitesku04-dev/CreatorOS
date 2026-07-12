import json

INPUT = "app/workflows/creatoros_realvisxl_v5_ipadapter_api.json"
OUTPUT = "app/workflows/creatoros_realvisxl_v6_ipadapter_api.json"

with open(INPUT) as f:
    wf = json.load(f)

# Find next available node id
next_id = max(int(k) for k in wf.keys()) + 1

unified_loader_id = str(next_id)
ipadapter_adv_id = str(next_id + 1)
load_image_id = str(next_id + 2)

# 1. Load reference image
wf[load_image_id] = {
    "class_type": "LoadImage",
    "inputs": {
        "image": "front.png"
    }
}

# 2. Unified Loader
wf[unified_loader_id] = {
    "class_type": "IPAdapterUnifiedLoader",
    "inputs": {
        "model": ["1", 0],
        "preset": "PLUS FACE (portraits)"
    }
}

# 3. IPAdapter Advanced
wf[ipadapter_adv_id] = {
    "class_type": "IPAdapterAdvanced",
    "inputs": {
        "model": [unified_loader_id, 0],
        "ipadapter": [unified_loader_id, 1],
        "image": [load_image_id, 0],
        "weight": 0.75,
        "weight_type": "linear",
        "combine_embeds": "concat",
        "start_at": 0.0,
        "end_at": 0.75,
        "embeds_scaling": "V only"
    }
}

# Redirect KSampler model input
wf["7"]["inputs"]["model"] = [ipadapter_adv_id, 0]

with open(OUTPUT, "w") as f:
    json.dump(wf, f, indent=2)

print(f"Created: {OUTPUT}")
