import math


class EyeTracker:

    # Mediapipe FaceMesh landmarks
    LEFT_EYE = [33, 160, 158, 133, 153, 144]
    RIGHT_EYE = [362, 385, 387, 263, 373, 380]

    def __init__(self):

        self.blink_count = 0

        self.closed = False

        self.closed_frames = 0

        # Better threshold for MediaPipe
        self.ear_threshold = 0.42

        # Frames required to consider eyes closed
        self.min_closed_frames = 2

    def distance(self, p1, p2):

        return math.sqrt(
            (p1.x - p2.x) ** 2 +
            (p1.y - p2.y) ** 2
        )

    def eye_aspect_ratio(self, landmarks, eye):

        left = landmarks[eye[0]]
        top1 = landmarks[eye[1]]
        top2 = landmarks[eye[2]]
        right = landmarks[eye[3]]
        bottom1 = landmarks[eye[4]]
        bottom2 = landmarks[eye[5]]

        horizontal = self.distance(left, right)

        if horizontal == 0:
            return 0

        vertical = (
            self.distance(top1, bottom1) +
            self.distance(top2, bottom2)
        ) / 2

        return vertical / horizontal

    def get_eye_status(self, face):

        landmarks = face.landmark

        left_ear = self.eye_aspect_ratio(
            landmarks,
            self.LEFT_EYE
        )

        right_ear = self.eye_aspect_ratio(
            landmarks,
            self.RIGHT_EYE
        )

        ear = (left_ear + right_ear) / 2

        # ----------------------------
        # Eyes Closed
        # ----------------------------

        if ear <= self.ear_threshold:

            status = "Closed"

            self.closed_frames += 1

            if self.closed_frames >= self.min_closed_frames:
                self.closed = True

        # ----------------------------
        # Eyes Open
        # ----------------------------

        else:

            status = "Open"

            if self.closed:

                self.blink_count += 1

            self.closed = False
            self.closed_frames = 0

        print(
            f"EAR:{ear:.3f} | "
            f"Left:{left_ear:.3f} | "
            f"Right:{right_ear:.3f} | "
            f"Status:{status} | "
            f"Blinks:{self.blink_count}"
        )

        return status, self.blink_count, round(ear, 3)