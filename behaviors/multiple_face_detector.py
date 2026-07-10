class MultipleFaceDetector:

    """
    Detects how many faces are visible.

    Tracks:
    - Number of faces
    - Student status
    - Multiple-face events
    """

    def __init__(self):

        self.multiple_face_events = 0
        self.previous_multiple = False

    def update(self, faces):

        face_count = len(faces) if faces else 0

        if face_count == 0:
            status = "No Face"

        elif face_count == 1:
            status = "Single Student"
            self.previous_multiple = False

        else:

            status = "Multiple Faces"

            if not self.previous_multiple:
                self.multiple_face_events += 1
                self.previous_multiple = True

        return {
            "face_count": face_count,
            "status": status,
            "multiple_face_events": self.multiple_face_events
        }