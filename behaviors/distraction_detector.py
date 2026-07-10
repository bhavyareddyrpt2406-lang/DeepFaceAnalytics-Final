import time


class DistractionDetector:

    def __init__(self):

        self.distraction_start = None
        self.distraction_events = 0
        self.current_reason = None

    def update(
        self,
        eye_direction,
        head_direction,
        face_present,
        multiple_faces
    ):

        current_time = time.time()

        reason = None

        # ---------------------------------
        # Detect Possible Distraction
        # ---------------------------------

        if not face_present:

            reason = "No Face"

        elif multiple_faces:

            reason = "Multiple Faces"

        elif eye_direction in [
            "Looking Left",
            "Looking Right",
            "Looking Up",
            "Looking Down"
        ]:

            reason = eye_direction

        elif head_direction != "Looking Straight":

            reason = head_direction

        # ---------------------------------
        # User is Focused
        # ---------------------------------

        if reason is None:

            self.distraction_start = None
            self.current_reason = None

            return {

                "status": "Focused",
                "reason": "-",
                "duration": 0,
                "events": self.distraction_events

            }

        # ---------------------------------
        # New Distraction Started
        # ---------------------------------

        if self.current_reason != reason:

            self.current_reason = reason
            self.distraction_start = current_time

        duration = current_time - self.distraction_start

        # ---------------------------------
        # Status Based on Duration
        # ---------------------------------

        if duration < 1:

            status = "Attentive"

        elif duration < 2.5:

            status = "Warning"

        else:

            status = "Distracted"

            # Count only once per distraction
            if int(duration) == 3:
                self.distraction_events += 1

        return {

            "status": status,
            "reason": reason,
            "duration": round(duration, 1),
            "events": self.distraction_events

        }