import json


path = "app/workflows/creatoros_realvisxl_v4_facedetailer_api.json"

wf = json.load(open(path))


# Fix detector

wf["10"]["inputs"] = {
    "model_name": "bbox/face_yolov8m.pt"
}


# Replace FaceDetailer inputs

wf["11"]["inputs"] = {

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

    "wildcard": "",

    "seed": 0,

    "steps": 20,

    "cfg": 5,

    "sampler_name": "dpmpp_2m_sde",

    "scheduler": "karras",

    "denoise": 0.35,

    "feather": 5,

    "noise_mask": True,

    "force_inpaint": True,

    "bbox_threshold": 0.5,

    "bbox_dilation": 10,

    "sam_dilation": 0,

    "sam_detection_hint": "center-1",

    "drop_size": 10,

    "cycle": 1,

    "sam_mask_hint_use_negative": "False",

    "sam_threshold": 0.93,

    "sam_bbox_expansion": 0,

    "guide_size": 512,

    "guide_size_for": "bbox",

    "guide_size_for_bbox": True,

    "bbox_crop_factor": 3,

    "sam_mask_hint_threshold": 0.7

}


# reconnect output

wf["9"]["inputs"]["images"] = [
    "11",
    0
]


json.dump(
    wf,
    open(path,"w"),
    indent=2
)


print("Fixed:", path)

