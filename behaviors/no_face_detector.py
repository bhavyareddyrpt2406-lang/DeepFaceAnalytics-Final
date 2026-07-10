import time


class NoFaceDetector:
    """
    Detects when the student's face disappears from the camera.

    Tracks:
    - Current status
    - Current absence duration
    - Total absence duration
    - Number of absence events
    - Longest absence
    """

    def __init__(self, absence_threshold=5):

        self.absence_threshold = absence_threshold

        self.face_visible = True
        self.absence_start = None

        self.current_absence = 0
        self.total_absence = 0

        self.absence_events = 0
        self.longest_absence = 0

    def update(self, face_detected):

        current_time = time.time()

        # -----------------------------
        # Face Present
        # -----------------------------
        if face_detected:

            if not self.face_visible:

                duration = current_time - self.absence_start

                self.total_absence += duration

                self.longest_absence = max(
                    self.longest_absence,
                    duration
                )

                self.current_absence = 0

            self.face_visible = True
            self.absence_start = None

            status = "Present"

        # -----------------------------
        # Face Missing
        # -----------------------------
        else:

            if self.face_visible:

                self.face_visible = False
                self.absence_start = current_time
                self.absence_events += 1

            self.current_absence = current_time - self.absence_start

            if self.current_absence >= self.absence_threshold:
                status = "Absent"
            else:
                status = "No Face"

        return {
            "status": status,
            "current_absence": round(self.current_absence, 1),
            "total_absence": round(self.total_absence, 1),
            "absence_events": self.absence_events,
            "longest_absence": round(self.longest_absence, 1)
        }