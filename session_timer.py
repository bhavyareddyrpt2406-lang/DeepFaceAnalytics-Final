import time


class SessionTimer:

    def __init__(self):
        self.start = time.time()

    def get_time(self):

        elapsed = int(time.time() - self.start)

        minutes = elapsed // 60
        seconds = elapsed % 60

        return f"{minutes:02}:{seconds:02}"