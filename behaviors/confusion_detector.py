import time


class ConfusionDetector:

    def __init__(self):

        self.start_time = None
        self.confusion_events = 0
        self.last_state = "Learning"

    def update(
        self,
        head_direction,
        eye_direction,
        eye_status,
        blink_count,
        yawn_status
    ):

        confusion_score = 0

        current_time = time.time()

        # --------------------------
        # Looking away
        # --------------------------

        if head_direction != "Looking Straight":
            confusion_score += 25

        # --------------------------
        # Eye gaze not centered
        # --------------------------

        if eye_direction != "Center":
            confusion_score += 25

        # --------------------------
        # Eyes closed
        # --------------------------

        if eye_status == "Closed":
            confusion_score += 20

        # --------------------------
        # Excessive blinking
        # --------------------------

        if blink_count >= 10:
            confusion_score += 15

        # --------------------------
        # Yawning
        # --------------------------

        if yawn_status == "Drowsy":
            confusion_score += 15

        confusion_score = min(confusion_score, 100)

        # --------------------------
        # State Detection
        # --------------------------

        if confusion_score >= 50:

            if self.start_time is None:
                self.start_time = current_time

            elapsed = current_time - self.start_time

            if elapsed >= 3:

                state = "Confused"

                if self.last_state != "Confused":
                    self.confusion_events += 1

            else:
                state = "Thinking"

        elif confusion_score >= 25:

            self.start_time = None
            state = "Thinking"

        else:

            self.start_time = None
            state = "Learning"

        self.last_state = state

        return {

            "state": state,
            "score": confusion_score,
            "events": self.confusion_events

        }