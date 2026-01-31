from flask import Flask, jsonify
import psutil
import os
import threading
import time

app = Flask(__name__)
leak_container = []

@app.route("/health")
def health():
    p = psutil.Process(os.getpid())
    return jsonify({
        "service": "payment",
        "cpu": psutil.cpu_percent(),
        "memory_mb": p.memory_info().rss / 1024 / 1024,
        "status": "healthy"
    })

@app.route("/leak")
def leak():
    global leak_container
    leak_container.append("X" * 100_000_000)  # ~100MB
    return jsonify({"message": "Memory leaked"})

@app.route("/stress")
def stress():
    def burn():
        while True:
            x = 9999999 * 9999999
    threading.Thread(target=burn).start()
    return jsonify({"message": "CPU stressed"})

@app.route("/crash")
def crash():
    os._exit(1)

if __name__ == "__main__":
    app.run(port=5001)
