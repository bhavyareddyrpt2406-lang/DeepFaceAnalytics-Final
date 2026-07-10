import time


class BehaviorEngine:

    def __init__(self):

        self.closed_start = None

    def analyze(
        self,
        head_direction,
        eye_direction,
        eye_status,
        confusion_state,
        yawn_status,
        face_present
    ):

        current = time.time()

        if not face_present:
            return "Away", 0, 99

        score = 100

        # Head direction
        if head_direction != "Looking Straight":
            score -= 20

        # Eye gaze
        if eye_direction in [
            "Looking Left",
            "Looking Right",
            "Looking Down"
        ]:
            score -= 25

        elif eye_direction == "Looking Up":
            score -= 8

        # Eyes closed
        if eye_status == "Closed":

            if self.closed_start is None:
                self.closed_start = current

        else:
            self.closed_start = None

        # Yawning
        if yawn_status == "Drowsy":
            return "Drowsy", 20, 95

        # Eyes closed for long
        if self.closed_start is not None:

            if current - self.closed_start >= 2:
                return "Drowsy", 15, 95

        score = max(0, min(score, 100))

        if confusion_state == "Confused":
            return "Thinking", score, min(score + 5, 99)

        if score >= 90:
            return "Focused", score, min(score + 5, 99)

        elif score >= 75:
            return "Attentive", score, min(score + 5, 99)

        elif score >= 45:
            return "Distracted", score, min(score + 5, 99)

        return "Away", score, min(score + 5, 99)