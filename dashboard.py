import cv2


class Dashboard:

    def draw(
        self,
        frame,
        status,
        score,
        confidence,
        emotion,
        gaze,
        eyes,
        blinks,
        fps,
        session_time,
        yawns=0,
        faces=1,
        distraction_events=0,
        confusion_state="Learning",
        confusion_score=0
    ):

        # ----------------------------
        # Dashboard Position
        # ----------------------------

        panel_w = 290
        panel_h = 250

        x = 20
        y = 80

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (x, y),
            (x + panel_w, y + panel_h),
            (20, 20, 20),
            -1
        )

        cv2.addWeighted(
            overlay,
            0.78,
            frame,
            0.22,
            0,
            frame
        )

        # ----------------------------
        # Header
        # ----------------------------

        cv2.rectangle(
            frame,
            (x, y),
            (x + panel_w, y + 35),
            (35, 35, 35),
            -1
        )

        cv2.putText(
            frame,
            "AI TUTOR ANALYTICS",
            (x + 12, y + 24),
            cv2.FONT_HERSHEY_DUPLEX,
            0.55,
            (0, 255, 120),
            1
        )

        # ----------------------------
        # Status Color
        # ----------------------------

        if status == "Focused":
            status_color = (0, 255, 0)

        elif status == "Attentive":
            status_color = (0, 255, 255)

        elif status == "Distracted":
            status_color = (0, 165, 255)

        else:
            status_color = (0, 0, 255)

        # ----------------------------
        # Metrics
        # ----------------------------

        yy = y + 55

        cv2.putText(
            frame,
            "LEARNING",
            (x + 12, yy),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.42,
            (170, 170, 170),
            1
        )

        yy += 22

        rows = [

            ("Status", status),
            ("Attention", f"{score}%"),
            ("Confidence", f"{confidence}%"),
            ("Session", session_time),

            ("Learning", confusion_state),
            ("Confusion", f"{confusion_score}%"),

            ("Eyes", eyes),
            ("Gaze", gaze),

            ("Faces", faces),
            ("Distractions", distraction_events)

        ]

        for label, value in rows:

            cv2.putText(
                frame,
                label,
                (x + 12, yy),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (170, 170, 170),
                1
            )

            color = status_color if label == "Status" else (255, 255, 255)

            cv2.putText(
                frame,
                str(value),
                (x + 145, yy),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.46,
                color,
                2
            )

            yy += 20

        # ----------------------------
        # Progress Bar
        # ----------------------------

        bar_x = x + 12
        bar_y = y + panel_h - 18
        bar_w = panel_w - 24

        cv2.rectangle(
            frame,
            (bar_x, bar_y),
            (bar_x + bar_w, bar_y + 7),
            (50, 50, 50),
            -1
        )

        fill = int((score / 100) * bar_w)

        cv2.rectangle(
            frame,
            (bar_x, bar_y),
            (bar_x + fill, bar_y + 7),
            status_color,
            -1
        )