from flask import Flask, render_template
import os

app = Flask(__name__)


@app.route("/")

def dashboard():

    with open("logs/alerts.log", "r") as log_file:

        alerts = log_file.readlines()

    alerts.reverse()

    high_count = sum("[HIGH]" in alert for alert in alerts)

    medium_count = sum("[MEDIUM]" in alert for alert in alerts)

    low_count = sum("[LOW]" in alert for alert in alerts)
    monitor_active = os.path.exists("monitor_status.txt")
    return render_template(
        
       "dashboard.html",
        alerts=alerts,
        high_count=high_count,
        medium_count=medium_count,
        low_count=low_count,
        monitor_active=monitor_active

    )


if __name__ == "__main__":

    app.run(debug=True)