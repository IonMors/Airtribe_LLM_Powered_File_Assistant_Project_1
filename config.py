# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
from pathlib import Path
import os

# Always load .env from the project root (same folder as config.py),
# regardless of the current working directory.
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL = os.getenv(
    "MODEL",
    "openai/gpt-oss-20b:free"
)

BASE_URL = "https://openrouter.ai/api/v1"