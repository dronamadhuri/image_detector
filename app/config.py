from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
INPUT_DIR = UPLOAD_DIR / "input"
OUTPUT_DIR = UPLOAD_DIR / "output"
