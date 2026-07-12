import json
import re

from app.core.ollama import chat

SYSTEM_PROMPT = """
You are an expert Instagram Reel reviewer.

Review the script.

Return ONLY valid JSON.

Format:

{
  "score": 1-10,
  "feedback": "short feedback",
  "rewrite": true
}
"""

def review(script):

    result = chat(
        f"{SYSTEM_PROMPT}\n\nScript:\n{script}"
    ).strip()

    # Remove markdown code fences
    result = re.sub(r"^```json\s*", "", result)
    result = re.sub(r"^```\s*", "", result)
    result = re.sub(r"\s*```$", "", result)

    # Extract first JSON object if extra text exists
    match = re.search(r"\{.*\}", result, re.DOTALL)

    if match:
        result = match.group(0)

    try:
        return json.loads(result)

    except Exception:
        print("\nQUALITY AGENT RAW RESPONSE\n")
        print(result)

        return {
            "score": 5,
            "feedback": "Could not parse model output.",
            "rewrite": False,
        }
