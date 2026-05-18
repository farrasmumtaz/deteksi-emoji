from fastapi import FastAPI, File, UploadFile
from deepface import DeepFace
import shutil
import os

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "AI Service Running"
    }

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    temp_file = f"temp_{file.filename}"

    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        result = DeepFace.analyze(
            img_path=temp_file,
            actions=['emotion'],
            enforce_detection=False
        )

        dominant_emotion = result[0]['dominant_emotion']

        emotions = result[0]['emotion']

        return {
            "success": True,
            "dominant_emotion": dominant_emotion,
            "emotions": {
                "angry": float(emotions['angry']),
                "disgust": float(emotions['disgust']),
                "fear": float(emotions['fear']),
                "happy": float(emotions['happy']),
                "sad": float(emotions['sad']),
                "surprise": float(emotions['surprise']),
                "neutral": float(emotions['neutral'])
            }
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)