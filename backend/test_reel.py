import asyncio
from app.agents.script_writer import generate_script
from app.agents.scene_planner import create_scenes
from app.agents.voice_agent import generate_voice


topic="Benefits of Walking"


print("SCRIPT")
script = generate_script(topic)

print(script)


print("\nSCENES")

scenes=create_scenes(script)

for s in scenes:
    print(s)


print("\nVOICE")

audio = asyncio.run(
    generate_voice(script)
)

print(audio)


print("\nDONE")
