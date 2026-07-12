from app.agents.research_agent import research
from app.agents.script_writer import generate_script
from app.agents.scene_planner import create_scenes
from app.agents.image_agent import generate_image
import json


topic = "Benefits of Walking for Fat Loss"


print("\n==============================")
print("CREATOROS FULL PIPELINE TEST")
print("==============================\n")


print("1. RESEARCH AGENT")
print("----------------")
facts = research(topic)
print(facts)


print("\n2. SCRIPT WRITER")
print("----------------")
script = generate_script(topic)
print(script)


print("\n3. SCENE PLANNER")
print("----------------")
scenes = create_scenes(script)
print(json.dumps(scenes, indent=2))


print("\n4. IMAGE GENERATION")
print("----------------")

for scene in scenes:
    prompt = scene["visual_prompt"]

    print(
        f"\nGenerating Scene {scene['scene']}..."
    )

    result = generate_image(prompt)

    print(result)


print("\n==============================")
print("CREATOROS TEST COMPLETE")
print("==============================")
