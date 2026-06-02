import shutil
from pathlib import Path

from app.config import INPUT_DIR

def save_file(upload_file, request_id: str):
    INPUT_DIR.mkdir(parents=True, exist_ok=True)

    original_filename = Path(upload_file.filename).name
    stored_filename = f"{request_id}_{original_filename}"
    file_path = INPUT_DIR / stored_filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)

    return str(file_path), stored_filename
