import math


class EyebrowDetector:

    # MediaPipe landmarks
    LEFT_EYEBROW = 70
    LEFT_EYE = 159

    RIGHT_EYEBROW = 300
    RIGHT_EYE = 386

    def distance(self, p1, p2):
        return math.sqrt(
            (p1.x - p2.x) ** 2 +
            (p1.y - p2.y) ** 2
        )

    def update(self, face):

        landmarks = face.landmark

        left_distance = self.distance(
            landmarks[self.LEFT_EYEBROW],
            landmarks[self.LEFT_EYE]
        )

        right_distance = self.distance(
            landmarks[self.RIGHT_EYEBROW],
            landmarks[self.RIGHT_EYE]
        )

        avg_distance = (left_distance + right_distance) / 2

        if avg_distance < 0.045:
            status = "Furrowed"
        else:
            status = "Normal"

        return {
            "status": status,
            "distance": round(avg_distance, 4)
        }