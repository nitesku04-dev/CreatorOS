import asyncio

from app.agents.script_writer import generate_script
from app.agents.scene_planner import create_scenes
from app.agents.image_agent import generate_image
from app.agents.voice_agent import generate_voice

from app.services.video_builder import create_video


topic = "Benefits of Walking for Fat Loss"


print("\nSCRIPT")
script = generate_script(topic)


print("\nSCENES")
scenes = create_scenes(script)


print("\nGENERATING IMAGES")

images=[]

for scene in scenes:

    print(
        "Scene",
        scene["scene"]
    )

    img = generate_image(
        scene["visual_prompt"]
    )

    images.append(img)

    print(img)



print("\nGENERATING VOICE")

audio = asyncio.run(
    generate_voice(script)
)

print(audio)



print("\nBUILDING VIDEO")

video = create_video(
    images,
    audio
)


print("\nDONE")
print(video)
