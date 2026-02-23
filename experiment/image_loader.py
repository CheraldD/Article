import os
from PIL import Image
import numpy as np

def load_images_from_folder(folder_path: str) -> dict:
    images = {}

    for filename in os.listdir(folder_path):
        # Добавил поддержку .jpg и .jpeg на всякий случай
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):
            path = os.path.join(folder_path, filename)
            
            # Конвертируем в RGB вместо L (Grayscale)
            img = Image.open(path).convert("RGB")  
            
            images[filename] = np.array(img, dtype=np.uint8)

    return images