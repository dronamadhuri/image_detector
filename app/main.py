from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.detector import detect_objects
from app.utils import save_file

app = FastAPI()

templates = Jinja2Templates(directory="templates")


# Home page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    with open("templates/index.html", "r") as f:
        return HTMLResponse(content=f.read())


# Upload API
@app.post("/upload/")
async def upload_image(
    file: UploadFile | None = File(default=None),
    image: UploadFile | None = File(default=None)
):
    upload = file or image
    if upload is None:
        raise HTTPException(
            status_code=400,
            detail="Upload an image using multipart/form-data with field name 'file' or 'image'."
        )

    request_id = uuid4().hex
    _, stored_filename = save_file(upload, request_id)

    return {
        "id": request_id,
        "filename": stored_filename
    }


# Upload + Detect API
@app.post("/detect/")
async def detect_image(
    file: UploadFile | None = File(default=None),
    image: UploadFile | None = File(default=None)
):
    upload = file or image
    if upload is None:
        raise HTTPException(
            status_code=400,
            detail="Upload an image using multipart/form-data with field name 'file' or 'image'."
        )

    request_id = uuid4().hex
    file_path, stored_filename = save_file(upload, request_id)
    result = detect_objects(file_path)

    return {
        "id": request_id,
        "filename": stored_filename,
        "input_path": file_path,
        "result": result
    }
