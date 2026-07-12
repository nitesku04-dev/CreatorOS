import edge_tts
import uuid
from pathlib import Path


OUTPUT_DIR = Path("../storage/audio")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


async def generate_voice(text: str):

    filename = OUTPUT_DIR / f"{uuid.uuid4()}.mp3"

    communicate = edge_tts.Communicate(
        text,
        "en-US-GuyNeural"
    )

    await communicate.save(str(filename))

    return str(filename)
