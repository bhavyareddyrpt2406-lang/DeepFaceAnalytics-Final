import cv2


class AnalyticsOverlay:

    def draw(
        self,
        frame,
        face,
        direction,
        eyes,
        blinks,
        ear,
        emotion,
        emotion_confidence,
        status,
        score,
        confidence,
        session_time
    ):

        h, w = frame.shape[:2]

        xs = [lm.x for lm in face.landmark]
        ys = [lm.y for lm in face.landmark]

        x1 = int(min(xs) * w)
        y1 = int(min(ys) * h)
        x2 = int(max(xs) * w)
        y2 = int(max(ys) * h)

        padding = 12

        x1 = max(10, x1 - padding)
        y1 = max(45, y1 - padding)
        x2 = min(w - 10, x2 + padding)
        y2 = min(h - 10, y2 + padding)

        # ---------------------------------
        # Status Color
        # ---------------------------------

        if status == "Focused":
            color = (0, 255, 120)

        elif status == "Attentive":
            color = (0, 255, 255)

        elif status == "Distracted":
            color = (0, 165, 255)

        elif status == "Away":
            color = (170, 170, 170)

        else:
            color = (0, 0, 255)

        length = 22
        thickness = 2

        # ---------------------------------
        # HUD Corners
        # ---------------------------------

        # Top Left
        cv2.line(frame, (x1, y1), (x1 + length, y1), color, thickness)
        cv2.line(frame, (x1, y1), (x1, y1 + length), color, thickness)

        # Top Right
        cv2.line(frame, (x2, y1), (x2 - length, y1), color, thickness)
        cv2.line(frame, (x2, y1), (x2, y1 + length), color, thickness)

        # Bottom Left
        cv2.line(frame, (x1, y2), (x1 + length, y2), color, thickness)
        cv2.line(frame, (x1, y2), (x1, y2 - length), color, thickness)

        # Bottom Right
        cv2.line(frame, (x2, y2), (x2 - length, y2), color, thickness)
        cv2.line(frame, (x2, y2), (x2, y2 - length), color, thickness)

        # ---------------------------------
        # Student Label
        # ---------------------------------

        label_w = 190
        label_h = 32

        cv2.rectangle(
            frame,
            (x1, y1 - label_h),
            (x1 + label_w, y1),
            (35, 35, 35),
            -1
        )

        cv2.putText(
            frame,
            "ACTIVE STUDENT",
            (x1 + 10, y1 - 10),
            cv2.FONT_HERSHEY_DUPLEX,
            0.55,
            color,
            1
        )

        # ---------------------------------
        # Emotion Badge
        # ---------------------------------

        cv2.rectangle(
            frame,
            (x2 - 110, y2 + 8),
            (x2, y2 + 35),
            (35, 35, 35),
            -1
        )

        cv2.putText(
            frame,
            emotion,
            (x2 - 100, y2 + 27),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        # ---------------------------------
        # LIVE
        # ---------------------------------

        cv2.circle(frame, (28, 28), 6, (0, 0, 255), -1)

        cv2.putText(
            frame,
            "LIVE",
            (40, 33),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (255, 255, 255),
            2
        )

        # ---------------------------------
        # REC
        # ---------------------------------

        cv2.circle(frame, (w - 35, 28), 6, (0, 0, 255), -1)

        cv2.putText(
            frame,
            "REC",
            (w - 78, 33),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (255, 255, 255),
            2
        )

        # ---------------------------------
        # Crosshair
        # ---------------------------------

        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        cv2.line(frame, (cx - 8, cy), (cx + 8, cy), color, 1)
        cv2.line(frame, (cx, cy - 8), (cx, cy + 8), color, 1)