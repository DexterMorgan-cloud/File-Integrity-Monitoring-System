from watchdog.observers import Observer
from hashing  import calculate_hash
from baseline import (
    get_baseline_hash,
    initialize_baseline
)
from logger import log_alert
from handlers import MyHandler
import time

import os
import sys

if "--init" in sys.argv:

    initialize_baseline()

    print("Baseline initialized.")

    exit()
path = "important-files"

event_handler = MyHandler()

observer = Observer()

observer.schedule(event_handler, path, recursive=True)

observer.start()

print("Monitoring started...")
with open("monitor_status.txt", "w") as status_file:

    status_file.write("ACTIVE")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    observer.stop()
    if os.path.exists("monitor_status.txt"):

     os.remove("monitor_status.txt")

observer.join()