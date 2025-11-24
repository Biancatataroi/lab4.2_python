from datetime import datetime

class Logger:

    FILE = "log.txt"

    @staticmethod
    def log(message):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(Logger.FILE, "a") as f:
            f.write(f"[{time}] {message}\n")
