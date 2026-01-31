from flask import Flask, render_template_string
import requests
import threading
import time

app = Flask(__name__)

SERVICES = {
    "payment": 5001,
    "user": 5002,
    "inventory": 5003
}

status = {}

HTML = """
<h2>AutoSRE Dashboard</h2>
{% for s,d in status.items() %}
<div style="padding:10px;margin:5px;background:{{d['color']}}">
{{s}} | CPU: {{d['cpu']}} | MEM: {{d['mem']}}
</div>
{% endfor %}
"""

def poll():
    while True:
        for s, p in SERVICES.items():
            try:
                r = requests.get(f"http://localhost:{p}/health", timeout=1).json()

                color = "lightgreen"
                if r["memory_mb"] > 300:
                    color = "red"

                status[s] = {
                    "cpu": round(r["cpu"], 2),
                    "mem": round(r["memory_mb"], 2),
                    "color": color
                }

            except:
                status[s] = {"cpu": "-", "mem": "-", "color": "red"}

        time.sleep(2)

@app.route("/")
def home():
    return render_template_string(HTML, status=status)

if __name__ == "__main__":
    threading.Thread(target=poll).start()
    app.run(port=9000)
