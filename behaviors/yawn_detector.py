import math
import time


class YawnDetector:

    UPPER_LIP = 13
    LOWER_LIP = 14

    LEFT_MOUTH = 78
    RIGHT_MOUTH = 308

    def __init__(self):

        self.mouth_open = False

        self.yawn_count = 0

        self.drowsy_until = 0

        self.open_start = None

    def distance(self, p1, p2):

        return math.sqrt(
            (p1.x - p2.x) ** 2 +
            (p1.y - p2.y) ** 2
        )

    def calculate_mar(self, face):

        landmarks = face.landmark

        vertical = self.distance(
            landmarks[self.UPPER_LIP],
            landmarks[self.LOWER_LIP]
        )

        horizontal = self.distance(
            landmarks[self.LEFT_MOUTH],
            landmarks[self.RIGHT_MOUTH]
        )

        if horizontal == 0:
            return 0

        return vertical / horizontal

    def update(self, face):

        mar = self.calculate_mar(face)

        threshold = 0.55

        current = time.time()

        # --------------------------
        # Mouth Opens
        # --------------------------

        if mar > threshold:

            if not self.mouth_open:

                self.mouth_open = True
                self.open_start = current

            status = "Mouth Open"

        # --------------------------
        # Mouth Closes
        # --------------------------

        else:

            if self.mouth_open:

                duration = current - self.open_start

                # Count only genuine yawns
                if duration >= 1.2:

                    self.yawn_count += 1
                    self.drowsy_until = current + 3

            self.mouth_open = False
            self.open_start = None

            status = "Normal"

        # --------------------------
        # Drowsy
        # --------------------------

        if current < self.drowsy_until:

            status = "Drowsy"

        return {

            "status": status,

            "mar": round(mar, 3),

            "yawn_count": self.yawn_count

        }