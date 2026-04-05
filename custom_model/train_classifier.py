import os
from azure.cognitiveservices.vision.customvision.training import CustomVisionTrainingClient
from msrest.authentication import ApiKeyCredentials
from dotenv import load_dotenv
from utils import upload_images, train_project

load_dotenv()

TRAINING_KEY = os.getenv("CUSTOM_VISION_TRAINING_KEY")
PROJECT_ID = os.getenv("CUSTOM_VISION_PROJECT_ID")
ENDPOINT = os.getenv("CUSTOM_VISION_TRAINING_ENDPOINT")
IMAGE_FOLDER = "../training-images"

credentials = ApiKeyCredentials(in_headers={"Training-key": TRAINING_KEY})
trainer = CustomVisionTrainingClient(ENDPOINT, credentials)

# Upload images & tags
upload_images(trainer, PROJECT_ID, IMAGE_FOLDER)

# Train model
iteration = train_project(trainer, PROJECT_ID)
print(f"Trained iteration: {iteration.id}")
