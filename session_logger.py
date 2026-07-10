import csv
import time
from collections import Counter


class SessionLogger:

    def __init__(self):

        self.logs = []
        self.last_log_time = 0
        self.session_start = time.time()

    def log(
        self,
        emotion,
        attention,
        confusion,
        eye_direction,
        head_direction,
        status,
        blink_count,
        yawn_count
    ):

        current_time = time.time()

        # Log once every second
        if current_time - self.last_log_time >= 1:

            self.logs.append({

                "Timestamp": time.strftime("%H:%M:%S"),
                "Session Time": round(current_time - self.session_start, 1),

                "Emotion": emotion,

                "Attention": attention,

                "Confusion": confusion,

                "Eye Direction": eye_direction,

                "Head Direction": head_direction,

                "Status": status,

                "Blink Count": blink_count,

                "Yawn Count": yawn_count

            })

            self.last_log_time = current_time

    def save_csv(self, filename="session_report.csv"):

        if len(self.logs) == 0:
            print("No session data to save.")
            return

        with open(filename, "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=self.logs[0].keys()
            )

            writer.writeheader()
            writer.writerows(self.logs)

        print(f"\nSession report saved as {filename}")

    def get_summary(self):

        if len(self.logs) == 0:
            return None

        total_records = len(self.logs)

        avg_attention = sum(
            log["Attention"] for log in self.logs
        ) / total_records

        avg_confusion = sum(
            log["Confusion"] for log in self.logs
        ) / total_records

        # Final cumulative blink count
        total_blinks = self.logs[-1]["Blink Count"]

        dominant_emotion = Counter(
            log["Emotion"] for log in self.logs
        ).most_common(1)[0][0]

        dominant_status = Counter(
            log["Status"] for log in self.logs
        ).most_common(1)[0][0]

        duration = int(time.time() - self.session_start)

        minutes = duration // 60
        seconds = duration % 60

        return {

            "records": total_records,

            "average_attention": round(avg_attention, 2),

            "average_confusion": round(avg_confusion, 2),

            "total_blinks": total_blinks,

            "dominant_emotion": dominant_emotion,

            "dominant_status": dominant_status,

            "duration": f"{minutes:02d}:{seconds:02d}"

        }

    def print_summary(self):

        summary = self.get_summary()

        if summary is None:
            return

        print("\n========================================")
        print("        AI TUTOR SESSION SUMMARY")
        print("========================================\n")

        print(f"Session Duration   : {summary['duration']}")
        print(f"Records Logged     : {summary['records']}")
        print(f"Average Attention  : {summary['average_attention']}%")
        print(f"Average Confusion  : {summary['average_confusion']}%")
        print(f"Total Blinks       : {summary['total_blinks']}")
        print(f"Dominant Emotion   : {summary['dominant_emotion']}")
        print(f"Dominant Status    : {summary['dominant_status']}")

        print("\n========================================\n")