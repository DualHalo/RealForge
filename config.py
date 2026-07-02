import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

class Config:
    APP_NAME = "RealForge"
    MODEL_ID = os.getenv("REALFORGE_MODEL_ID", "black-forest-labs/FLUX.1-schnell")
    OUTPUT_DIR = BASE_DIR / os.getenv("REALFORGE_OUTPUT_DIR", "outputs")
    HOST = os.getenv("REALFORGE_HOST", "127.0.0.1")
    PORT = int(os.getenv("REALFORGE_PORT", "7868"))
    DEVICE = os.getenv("REALFORGE_DEVICE", "auto")
    MAX_GALLERY_ITEMS = 36
