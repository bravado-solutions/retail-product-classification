import os

def upload_images(trainer, project_id, image_folder):
    for product in os.listdir(image_folder):
        tag = trainer.create_tag(project_id, product)
        folder_path = os.path.join(image_folder, product)
        for img in os.listdir(folder_path):
            img_path = os.path.join(folder_path, img)
            with open(img_path, "rb") as image_data:
                trainer.create_images_from_data(project_id, image_data.read(), [tag.id])
    print("Images uploaded and tagged successfully.")

def train_project(trainer, project_id):
    iteration = trainer.train_project(project_id)
    while iteration.status != "Completed":
        iteration = trainer.get_iteration(project_id, iteration.id)
    trainer.publish_iteration(project_id, iteration.id, "retail-classifier", os.getenv("CUSTOM_VISION_PREDICTION_KEY"))
    print("Project trained and published.")
    return iteration
