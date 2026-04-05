from fastapi import FastAPI, UploadFile, File
from custom_model.train_classifier import train_classifier
from prebuilt_model.classify_prebuilt import classify_image_prebuilt
from ocr.read_text import read_text
import shutil
import os

app = FastAPI()

UPLOAD_FOLDER = "uploaded_images"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.post("/train")
def train_model():
    from custom_model.train_classifier import train_classifier
    train_classifier()
    return {"status": "Custom model trained successfully"}

@app.post("/predict")
def predict_image(file: UploadFile = File(...)):
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(filepath, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # OCR text extraction
    text_labels = read_text(filepath)

    # Custom model classification
    # For demo, placeholder using prebuilt
    predictions = classify_image_prebuilt(filepath)
    
    return {"predictions": predictions, "text_labels": text_labels}
