import math


class IrisTracker:

    LEFT_IRIS = [474, 475, 476, 477]
    RIGHT_IRIS = [469, 470, 471, 472]

    LEFT_EYE_LEFT = 33
    LEFT_EYE_RIGHT = 133
    LEFT_EYE_TOP = 159
    LEFT_EYE_BOTTOM = 145

    RIGHT_EYE_LEFT = 362
    RIGHT_EYE_RIGHT = 263
    RIGHT_EYE_TOP = 386
    RIGHT_EYE_BOTTOM = 374

    def distance(self, p1, p2):

        return math.sqrt(
            (p1.x - p2.x) ** 2 +
            (p1.y - p2.y) ** 2
        )

    def get_eye_direction(self, face):

        lm = face.landmark

        left_iris = lm[475]
        right_iris = lm[470]

        # --------------------------
        # Horizontal
        # --------------------------

        left_x = (
            (left_iris.x - lm[self.LEFT_EYE_LEFT].x) /
            (lm[self.LEFT_EYE_RIGHT].x - lm[self.LEFT_EYE_LEFT].x)
        )

        right_x = (
            (right_iris.x - lm[self.RIGHT_EYE_LEFT].x) /
            (lm[self.RIGHT_EYE_RIGHT].x - lm[self.RIGHT_EYE_LEFT].x)
        )

        x_ratio = (left_x + right_x) / 2

        # --------------------------
        # Vertical
        # --------------------------

        left_y = (
            (left_iris.y - lm[self.LEFT_EYE_TOP].y) /
            (lm[self.LEFT_EYE_BOTTOM].y - lm[self.LEFT_EYE_TOP].y)
        )

        right_y = (
            (right_iris.y - lm[self.RIGHT_EYE_TOP].y) /
            (lm[self.RIGHT_EYE_BOTTOM].y - lm[self.RIGHT_EYE_TOP].y)
        )

        y_ratio = (left_y + right_y) / 2

        print(
            f"X:{x_ratio:.3f}  Y:{y_ratio:.3f}"
        )

        # --------------------------
        # LEFT / RIGHT
        # --------------------------

        if x_ratio < 0.32:
            return "Looking Left"

        if x_ratio > 0.68:
            return "Looking Right"

        # --------------------------
        # UP / DOWN
        # --------------------------

        if y_ratio < 0.22:
            return "Looking Up"

        if y_ratio > 0.78:
            return "Looking Down"

        return "Center"