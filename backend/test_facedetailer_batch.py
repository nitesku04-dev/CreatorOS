import json
import random
import time

from app.services.comfyui import queue_prompt


WORKFLOW = "app/workflows/creatoros_realvisxl_v4_facedetailer_api.json"


prompt = """
Indian female lifestyle creator,
age 30,
same person in every image,
walking in Bangalore wellness park,
morning golden sunlight,
casual athletic clothing,
natural confident expression,
creator reel photography,
real human skin texture,
documentary lifestyle photography,
premium wellness brand campaign
"""


negative = """
cgi,
3d render,
plastic skin,
doll face,
beauty filter,
fake skin,
extra fingers,
bad hands,
deformed face,
asymmetrical eyes,
unrealistic anatomy,
long limbs,
fashion model proportions
"""


print("="*70)
print("CREATOROS FACEDetailer BATCH TEST")
print("="*70)


for i in range(1,9):

    wf=json.load(open(WORKFLOW))

    wf["4"]["inputs"]["text"] = prompt
    wf["5"]["inputs"]["text"] = negative

    seed=random.randint(
        0,
        999999999
    )

    wf["7"]["inputs"]["seed"] = seed

    print(
        f"\nImage {i}/8"
    )

    print(
        "Seed:",
        seed
    )

    response=queue_prompt(wf)

    print(response)

    time.sleep(2)


print("\nBATCH SUBMITTED")
