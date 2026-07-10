from deepface import DeepFace
import cv2


class EmotionAnalyzer:

    def __init__(self):

        self.last_emotion = "Neutral"
        self.last_confidence = 100

    def analyze(self, frame):

        try:

            result = DeepFace.analyze(
                frame,
                actions=["emotion"],
                enforce_detection=False,
                detector_backend="opencv",
                silent=True
            )

            if isinstance(result, list):
                result = result[0]

            emotion = result["dominant_emotion"]

            confidence = result["emotion"][emotion]

            self.last_emotion = emotion.capitalize()
            self.last_confidence = round(confidence, 1)

        except Exception:

            pass

        return self.last_emotion, self.last_confidence