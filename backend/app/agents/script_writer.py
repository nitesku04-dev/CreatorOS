from app.core.ollama import chat
from app.agents.quality_agent import review
from app.agents.research_agent import research
from app.services.memory import save_content
from app.services.project import create_project

SYSTEM_PROMPT = """
You are an expert fitness content creator.

Write ONLY narration for a 45-second Instagram Reel.

Rules:

- Hook in first 2 seconds.
- Conversational.
- Short sentences.
- Educational.
- Motivational.
- No emojis.
- No titles.
- No scene directions.
- No camera directions.
- No hashtags.
- Finish with a CTA.
"""


def rewrite_script(script, feedback):

    prompt = f"""
{SYSTEM_PROMPT}

Rewrite this script.

Improve it using this feedback:

{feedback}

Return ONLY the final narration.

Original Script:

{script}
"""

    return chat(prompt).strip()

def generate_script(topic):

    project_id, folder = create_project(topic)

    facts = research(topic)

    prompt = f"""
{SYSTEM_PROMPT}

Topic:
{topic}

Research:
{facts}
"""

    script = chat(prompt).strip()

    quality = review(script)

    if quality["rewrite"] and quality["score"] < 8:
        script = rewrite_script(
            script,
            quality["feedback"]
        )

        quality = review(script)

    save_content(topic, facts, script)

    (folder / "research.txt").write_text(facts)
    (folder / "script.txt").write_text(script)
    
    from app.services.manifest import save_manifest

    save_manifest(folder,{
        "topic": topic,
        "research":"research.txt",
        "script":"script.txt",
        "project_id":project_id
    })

    return {
        "project_id": project_id,
        "folder": str(folder),
        "script": script,
        "quality": quality
    }
