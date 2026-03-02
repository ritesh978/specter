import threading
import itertools
import sys
import time


class Spinner:
    def __init__(self, message="Processing"):
        self.spinner = itertools.cycle(["|", "/", "-", "\\"])
        self.stop_running = False
        self.thread = None
        self.message = message

    def start(self):
        def run():
            while not self.stop_running:
                sys.stdout.write(f"\r{self.message} {next(self.spinner)}")
                sys.stdout.flush()
                time.sleep(0.1)

        self.thread = threading.Thread(target=run)
        self.thread.start()

    def stop(self):
        self.stop_running = True
        self.thread.join()

        # Clear line properly
        sys.stdout.write("\r" + " " * 80 + "\r")
        sys.stdout.flush()
