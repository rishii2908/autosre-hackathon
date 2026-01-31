from flask import Flask, jsonify
import psutil, os, threading

app = Flask(__name__)
leak_container = []

@app.route("/health")
def health():
    p = psutil.Process(os.getpid())
    return jsonify({
        "service": "inventory",
        "cpu": psutil.cpu_percent(),
        "memory_mb": p.memory_info().rss / 1024 / 1024,
        "status": "healthy"
    })

@app.route("/leak")
def leak():
    leak_container.append("X"*100_000_000)
    return jsonify({"message":"leaked"})

@app.route("/stress")
def stress():
    def burn():
        while True:
            88888*88888
    threading.Thread(target=burn).start()
    return jsonify({"message":"cpu stress"})

@app.route("/crash")
def crash():
    os._exit(1)

if __name__ == "__main__":
    app.run(port=5003)
