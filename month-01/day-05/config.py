import os

from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR/".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing"
    )

if not MODEL_NAME:
    raise ValueError(
        "GEMINI_MODEL is missing"
    )




