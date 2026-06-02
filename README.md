Image Object Detection API (FastAPI)

This project is a simple FastAPI-based image upload and object detection system. It allows users to upload images from their laptop using a web form or Postman, processes the image, and returns a result showing whether the image passed or failed based on basic detection logic.

🚀 What this project does
You can upload an image from your laptop
The image gets stored in a local folder on your system
The backend analyzes the image using simple rule-based logic
It returns a result like PASS or FAIL
It also gives a reason and detected objects
It has a simple web page for uploading images
It also works with Postman for API testing
📁 Project structure

The project has a main folder called image_detector.

Inside it:

app folder contains backend logic
(main.py, detector.py, utils.py, config.py)
uploads folder stores images
inside it there are two folders:
input (original uploaded images)
output (future processed images)
templates folder contains the frontend web page
(index.html)
requirements.txt contains all dependencies
⚙️ How to run the project

First install all dependencies using pip install -r requirements.txt.

Then start the server using uvicorn app.main:app --reload.

After that, open your browser and go to http://127.0.0.1:8000.

🌐 How to use the web form

When you open the browser link, you will see a simple upload page.

You just:

Click choose file
Select an image from your laptop
Click upload

The system will process the image and return a result.

📬 API usage (Postman)

You can also test using Postman.

Method: POST
URL: http://127.0.0.1:8000/detect/
Body type: form-data
Key: file (type = File)
Select image from laptop and send request
📊 How detection works

Right now, the system uses simple rule-based logic:

If image width and height are greater than or equal to 500 pixels → PASS
If image is smaller → FAIL

It also returns:

Reason for PASS/FAIL
List of detected objects (dummy values for now)
Confidence score (basic simulation)
📂 Where images are stored

When you upload an image:

Original image goes to uploads/input folder
(Future upgrade) processed image will go to uploads/output folder
🧠 Future upgrades

This project can be improved by adding:

Real YOLO object detection model
Bounding boxes on images
Saving processed images in output folder
Dashboard to view history of uploads
Deploying project online (Render / AWS)
Frontend improvement using React
👨‍💻 Summary

This is a beginner-friendly AI project that demonstrates how image upload, backend processing, and API testing works using FastAPI. It is a good foundation for building real-world computer vision applications.
