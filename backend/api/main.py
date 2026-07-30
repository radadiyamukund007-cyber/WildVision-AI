from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import tensorflow as tf
import numpy as np
from PIL import Image
import io
import json
from api.wikipedia_service import get_animal_info


app = FastAPI(
    title="WildVisiom AI API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = "models/animal_classifier.keras"

model = tf.keras.models.load_model(
    MODEL_PATH
)

with open(
    "models/class_names.json",
    "r"
) as f:

    class_names = json.load(f)

IMG_SIZE = 224

@app.get("/")
def home():
    return {
        "message":
        "WildVision AI API Running"
    }

@app.post("/predict")
async def predict_animal(
    file: UploadFile = File(...)
):
    image_bytes = await file.read()

    image = Image.open(
        io.BytesIO(image_bytes)
    )

    image = image.convert(
        "RGB"
    )

    img = image.resize(
        (IMG_SIZE, IMG_SIZE)
    )

    img_array = np.array(img)
  

    img_array = np.array(img) / 255.0

    img_array = np.expand_dims(
        img_array,
        axis=0
    )

    prediction = model.predict(
        img_array
    )

    predicted_index = np.argmax(
        prediction
    )

    confidence = float(
        np.max(prediction)
    )

    animal_name = class_names[
        predicted_index
    ]

    animal_info = get_animal_info(animal_name)

    return {

        "animal":
        animal_name,

        "confidence":
        round(
            confidence * 100,
            2
        ),
        "information": animal_info
    }