import cv2
from deepface import DeepFace

def detect_face_mood(image_path):
    try:
        result = DeepFace.analyze(img_path=image_path, actions=['emotion'])
        mood = result[0]['dominant_emotion']
        return mood
    except Exception as e:
        return f"Error: {str(e)}"
