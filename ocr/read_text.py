import os
from azure.ai.vision.imageanalysis import ImageAnalysisClient, VisualFeatures
from azure.core.credentials import AzureKeyCredential
from PIL import Image, ImageDraw

VISION_KEY = os.getenv("AZURE_AI_VISION_KEY")
VISION_ENDPOINT = os.getenv("AZURE_AI_VISION_ENDPOINT")

client = ImageAnalysisClient(endpoint=VISION_ENDPOINT, credential=AzureKeyCredential(VISION_KEY))

def read_text(image_path):
    with open(image_path, "rb") as image_data:
        result = client.analyze(image_data=image_data, visual_features=[VisualFeatures.READ])
    text = []
    if result.read:
        for block in result.read.blocks:
            for line in block.lines:
                text.append(line.text)
    return text