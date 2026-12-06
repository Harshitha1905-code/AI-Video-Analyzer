import os
from dotenv import load_dotenv

load_dotenv()

MODE = os.getenv("MODE", "local")

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/generate"
)

VISION_MODEL = os.getenv(
    "VISION_MODEL",
    "llama3.2-vision:11b"
)

WHISPER_MODEL = os.getenv("WHISPER_MODEL", "base")

MAX_FRAMES = int(os.getenv("MAX_FRAMES", "8"))
