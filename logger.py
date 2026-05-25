from datetime import datetime
import time

recent_events = {}


def log_alert(event_type, filepath, severity):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    event_key = (event_type, filepath)

    current_time = time.time()

    if event_key in recent_events:

        if current_time - recent_events[event_key] < 1:

            return

    recent_events[event_key] = current_time

    log_entry = (
        f"[{timestamp}] [{severity}] "
        f"{event_type}: {filepath}\n"
    )

    with open("logs/alerts.log", "a") as log_file:

        log_file.write(log_entry)

    print(log_entry)