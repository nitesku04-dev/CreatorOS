from app.core.ollama import chat

SYSTEM_PROMPT = """
You are a fitness researcher.

Rules:
- Use evidence-based information.
- Do not invent statistics.
- If uncertain, say 'Unknown'.
- Return exactly 5 concise bullet points.
- No introduction or conclusion.
"""

def research(topic: str):
    return chat(f"{SYSTEM_PROMPT}\n\nTopic: {topic}")
