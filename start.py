import subprocess
import time


monitor_process = subprocess.Popen(
    ["python", "monitor.py"]
)

app_process = subprocess.Popen(
    ["python", "app.py"]
)


print("FIM System Started Successfully")


try:

    while True:

        time.sleep(1)

except KeyboardInterrupt:

    print("\nShutting down FIM System...")

    monitor_process.terminate()

    app_process.terminate()

    print("System stopped.")