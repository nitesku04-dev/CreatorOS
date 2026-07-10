from app.core.ollama import chat
from app.agents.research_agent import research
from app.services.memory import save_content

SYSTEM_PROMPT = """
You are an expert fitness content creator.

Create a 45-second faceless Instagram Reel narration.

Rules:
- Strong hook in first sentence.
- Educational and motivational.
- Evidence-based.
- Short spoken sentences.
- No hashtags.
- No scene directions.
- Return only narration.
"""

def generate_script(topic: str):
    facts = research(topic)

    prompt = f"""
{SYSTEM_PROMPT}

Topic:
{topic}

Research:
{facts}
"""

    script = chat(prompt)

    save_content(topic, facts, script)

    return script
