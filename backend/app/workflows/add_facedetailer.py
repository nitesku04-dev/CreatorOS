import json
from pathlib import Path


SOURCE = Path(
    "app/workflows/creatoros_realvisxl_v3_api.json"
)

OUTPUT = Path(
    "app/workflows/creatoros_realvisxl_v4_facedetailer_api.json"
)


def add_node(wf, node_id, class_type, inputs):

    wf[str(node_id)] = {
        "class_type": class_type,
        "inputs": inputs
    }


def main():

    wf = json.loads(
        SOURCE.read_text()
    )


    # ----------------------------------------
    # Ultralytics detector
    # ----------------------------------------

    add_node(
        wf,
        10,
        "UltralyticsDetectorProvider",
        {
            "model_name": "face_yolov8m.pt"
        }
    )


    # ----------------------------------------
    # FaceDetailer
    # ----------------------------------------

    add_node(
        wf,
        11,
        "FaceDetailer",
        {
            "image": [
                "8",
                0
            ],

            "model": [
                "1",
                0
            ],

            "clip": [
                "1",
                1
            ],

            "vae": [
                "1",
                2
            ],

            "positive": [
                "4",
                0
            ],

            "negative": [
                "5",
                0
            ],

            "bbox_detector": [
                "10",
                0
            ],

            "guide_size": 512,

            "guide_size_for_bbox": True,

            "max_size": 768,

            "steps": 20,

            "cfg": 5.0,

            "sampler_name": "dpmpp_2m_sde",

            "scheduler": "karras",

            "denoise": 0.35,

            "feather": 5,

            "noise_mask": True,

            "force_inpaint": True
        }
    )


    # ----------------------------------------
    # Redirect output
    # FaceDetailer -> SaveImage
    # ----------------------------------------

    wf["9"]["inputs"]["images"] = [
        "11",
        0
    ]


    OUTPUT.write_text(
        json.dumps(
            wf,
            indent=2
        )
    )


    print(
        "Created:",
        OUTPUT
    )


if __name__ == "__main__":
    main()
