import time
from services.queue import run_in_background


def long_task():
    print("Started...")
    time.sleep(5)
    print("Finished!")


print("Launching task...")

run_in_background(long_task)

print("Main program continues immediately...")

time.sleep(6)