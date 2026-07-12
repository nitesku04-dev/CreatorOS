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
premium wellness brand campaign,

average adult height,
petite realistic proportions,
normal torso length,
natural leg length,
shorter realistic human proportions,
not a tall model,
everyday person proportions,

hands naturally relaxed,
natural finger placement,
realistic hands,

subject occupying 40 percent of frame,
full lifestyle composition,
more environmental context,
camera slightly farther away
"""


negative = """
cgi,
3d render,
plastic skin,
doll face,
beauty filter,
fake skin,

tall model,
long legs,
elongated body,
long torso,
fashion model proportions,
runway model,

extra fingers,
missing fingers,
six fingers,
mutated hands,
deformed hands,
bad anatomy,

asymmetrical eyes,
distorted face,
unrealistic human proportions
"""


print("=" * 70)
print("CREATOROS FACDETAILER 10 IMAGE TEST")
print("=" * 70)


for i in range(1, 11):

    wf = json.load(open(WORKFLOW))

    wf["4"]["inputs"]["text"] = prompt
    wf["5"]["inputs"]["text"] = negative

    seed = random.randint(
        0,
        999999999
    )

    wf["7"]["inputs"]["seed"] = seed

    print()
    print(f"Submitting image {i}/10")
    print("Seed:", seed)

    response = queue_prompt(wf)

    print(response)

    time.sleep(2)


print()
print("=" * 70)
print("10 IMAGE BATCH SUBMITTED")
print("=" * 70)

