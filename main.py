import cv2

from detector import FaceDetector
from eye_tracker import EyeTracker
from iris_tracker import IrisTracker
from analytics_overlay import AnalyticsOverlay
from attention_analyzer import AttentionAnalyzer
from session_timer import SessionTimer
from dashboard import Dashboard
from fps_counter import FPSCounter
from session_logger import SessionLogger
from behaviors.no_face_detector import NoFaceDetector
from behaviors.multiple_face_detector import MultipleFaceDetector
from behaviors.yawn_detector import YawnDetector
from behaviors.distraction_detector import DistractionDetector
from behaviors.confusion_detector import ConfusionDetector
from emotion_analyzer import EmotionAnalyzer


# ----------------------------------
# Initialize Modules
# ----------------------------------

detector = FaceDetector()
eye_tracker = EyeTracker()
iris_tracker = IrisTracker()
overlay = AnalyticsOverlay()
emotion_analyzer = EmotionAnalyzer()
attention = AttentionAnalyzer()
timer = SessionTimer()
dashboard = Dashboard()
fps_counter = FPSCounter()
logger = SessionLogger()
no_face_detector = NoFaceDetector()
multiple_face_detector = MultipleFaceDetector()
yawn_detector = YawnDetector()
distraction_detector = DistractionDetector()
confusion_detector = ConfusionDetector()


# ----------------------------------
# Webcam
# ----------------------------------

cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    if not success:
        break

    fps = fps_counter.get_fps()
    session_time = timer.get_time()

    results = detector.detect(frame)

    # ----------------------------------
    # Behavior Modules
    # ----------------------------------

    face_info = no_face_detector.update(
        results.multi_face_landmarks is not None
    )

    multiple_face_info = multiple_face_detector.update(
        results.multi_face_landmarks
    )

    

    # ----------------------------------
    # Default Values
    # ----------------------------------

    direction = "No Face"
    eye_status = "No Face"
    eye_direction = "Unknown"
    blink_count = 0
    ear = 0

    emotion = "Unknown"
    emotion_confidence = 0

    status = "Away"
    attention_score = 0
    confidence = 0

    yawn_info = {
        "status": "Normal",
        "mar": 0,
        "yawn_count": 0
    }

    distraction_info = {
        "status": "Focused",
        "reason": "-",
        "duration": 0,
        "events": 0
    }

    confusion_info = {

            "state":"Learning",
            "score":0,
            "events":0

        }

    # ----------------------------------
    # Face Detected
    # ----------------------------------

    if results.multi_face_landmarks:

        face = results.multi_face_landmarks[0]

        # ----------------------------------
        # Yawn Detection
        # ----------------------------------
        yawn_info = yawn_detector.update(face)
        
                

        emotion, emotion_confidence = emotion_analyzer.analyze(frame)

        # ----------------------------------
        # Eye Direction
        # ----------------------------------

        eye_direction = iris_tracker.get_eye_direction(face)

        # ----------------------------------
        # Eye Tracking
        # ----------------------------------

        eye_status, blink_count, ear = eye_tracker.get_eye_status(face)

        # ----------------------------------
        # Head Direction
        # ----------------------------------

        left_cheek = face.landmark[234]
        right_cheek = face.landmark[454]
        nose = face.landmark[1]

        left_dist = nose.x - left_cheek.x
        right_dist = right_cheek.x - nose.x

        difference = left_dist - right_dist

        if difference > 0.03:
            direction = "Looking Right"

        elif difference < -0.03:
            direction = "Looking Left"

        else:
            direction = "Looking Straight"

        # ----------------------------------
        # Confusion Detection
        # ----------------------------------

        confusion_info = confusion_detector.update(
            head_direction=direction,
            eye_direction=eye_direction,
            eye_status=eye_status,
            blink_count=blink_count,
            yawn_status=yawn_info["status"]
        )

        # ----------------------------------
        # Distraction Detection
        # ----------------------------------

        distraction_info = distraction_detector.update(
            eye_direction=eye_direction,
            head_direction=direction,
            face_present=True,
            multiple_faces=multiple_face_info["face_count"] > 1
        )

        # ----------------------------------
        # Attention Analysis
        # ----------------------------------

        status, attention_score, confidence = attention.analyze(
                direction,
                eye_status,
                eye_direction,
                blink_count,
                yawn_info["status"]
            )
        

        # ----------------------------------
        # Analytics Overlay
        # ----------------------------------

        overlay.draw(
            frame=frame,
            face=face,
            direction=direction,
            eyes=eye_status,
            blinks=blink_count,
            ear=ear,
            emotion=emotion,
            emotion_confidence=emotion_confidence,
            status=status,
            score=attention_score,
            confidence=confidence,
            session_time=session_time
        )

    # ----------------------------------
    # No Face
    # ----------------------------------

    else:

        cv2.putText(
            frame,
            face_info["status"],
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        cv2.putText(
            frame,
            f"Absent : {face_info['current_absence']:.1f}s",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Events : {face_info['absence_events']}",
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

    # ----------------------------------
    # Dashboard
    # ----------------------------------

    dashboard.draw(
        frame=frame,
        status=status,
        score=attention_score,
        confidence=confidence,
        emotion=emotion,
        gaze=eye_direction,
        eyes=eye_status,
        blinks=blink_count,
        fps=fps,
        session_time=session_time,
        yawns=yawn_info["yawn_count"],
        faces=multiple_face_info["face_count"],
        distraction_events=distraction_info["events"],
        confusion_state=confusion_info["state"],
        confusion_score=confusion_info["score"]
        
    )
    logger.log(
        emotion=emotion,
        attention=attention_score,
        confusion=confusion_info["score"],
        eye_direction=eye_direction,
        head_direction=direction,
        status=status,
        blink_count=blink_count,
        yawn_count=yawn_info["yawn_count"]
    )

    # ----------------------------------
    # Show Window
    # ----------------------------------

    cv2.imshow("AI Tutor Vision", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        logger.save_csv()
        logger.print_summary()
        break

cap.release()
cv2.destroyAllWindows()