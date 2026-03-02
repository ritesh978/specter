import time
import threading


class RateLimiter:
    """
    Simple thread-safe rate limiter.
    Ensures minimum delay between requests.
    """

    def __init__(self, delay):
        self.delay = delay
        self.lock = threading.Lock()
        self.last_call = 0

    def wait(self):
        if not self.delay:
            return

        with self.lock:
            now = time.time()
            elapsed = now - self.last_call
            if elapsed < self.delay:
                time.sleep(self.delay - elapsed)
            self.last_call = time.time()
