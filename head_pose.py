import mediapipe as mp

class HeadPoseEstimator:

    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True
        )

    def estimate(self, frame):

        rgb = frame[:, :, ::-1]
        results = self.face_mesh.process(rgb)

        if not results.multi_face_landmarks:
            return "No Face"

        face = results.multi_face_landmarks[0]

        # Nose
        nose = face.landmark[1]

        # Left & Right cheek
        left = face.landmark[234]
        right = face.landmark[454]

        # Forehead & Chin
        top = face.landmark[10]
        bottom = face.landmark[152]

        horizontal = nose.x - (left.x + right.x) / 2
        vertical = nose.y - (top.y + bottom.y) / 2

        print(horizontal, vertical)

        if horizontal < -0.03:
            return "Looking Left"

        elif horizontal > 0.03:
            return "Looking Right"

        elif vertical < -0.04:
            return "Looking Up"

        elif vertical > 0.04:
            return "Looking Down"

        else:
            return "Looking Straight"