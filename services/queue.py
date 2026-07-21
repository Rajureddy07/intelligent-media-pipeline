from threading import Thread
import traceback


def run_in_background(target, *args):
    def wrapper():
        try:
            target(*args)
        except Exception:
            traceback.print_exc()

    thread = Thread(
        target=wrapper,
        daemon=True
    )

    thread.start()

    return thread