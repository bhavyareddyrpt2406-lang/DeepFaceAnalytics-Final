import time


class AttentionAnalyzer:

    def __init__(self):

        self.away_start = None
        self.closed_start = None

    def analyze(
        self,
        direction,
        eye_status,
        eye_direction,
        blink_count,
        yawn_status
    ):

        current_time = time.time()

        score = 100

        # -----------------------
        # No Face
        # -----------------------

        if direction == "No Face":
            return "Away", 0, 99

        # -----------------------
        # Eye Gaze
        # -----------------------

        if eye_direction in ["Looking Left", "Looking Right"]:

            if self.away_start is None:
                self.away_start = current_time

            duration = current_time - self.away_start

            if duration >= 3:
                score -= 35

            elif duration >= 2:
                score -= 20

            elif duration >= 1:
                score -= 10

        elif eye_direction == "Looking Down":

            score -= 15
            self.away_start = None

        elif eye_direction == "Looking Up":

            # Looking up usually means thinking
            score -= 5
            self.away_start = None

        else:

            self.away_start = None

        # -----------------------
        # Head Direction
        # -----------------------

        if direction != "Looking Straight":
            score -= 10

        # -----------------------
        # Eyes Closed
        # -----------------------

        if eye_status == "Closed":

            if self.closed_start is None:
                self.closed_start = current_time

        else:

            self.closed_start = None

        # -----------------------
        # Blink Behaviour
        # -----------------------

        # Very frequent blinking can indicate loss of focus
        if blink_count > 20:
            score -= 5

        # -----------------------
        # Clamp
        # -----------------------

        score = max(0, min(100, score))

        # -----------------------
        # Drowsiness
        # -----------------------

        if yawn_status == "Drowsy":
            return "Drowsy", 25, 95

        if self.closed_start is not None:

            if current_time - self.closed_start >= 2:
                return "Drowsy", 20, 95

        # -----------------------
        # Final Status
        # -----------------------

        if score >= 90:

            status = "Focused"

        elif score >= 70:

            status = "Attentive"

        elif score >= 45:

            status = "Distracted"

        else:

            status = "Away"

        confidence = min(99, score + 5)

        return status, score, confidence