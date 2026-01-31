import requests
import time
import subprocess
import threading
from datetime import datetime

SERVICES = {
    "payment": 5001,
    "user": 5002,
    "inventory": 5003
}

baseline = {}
learning_samples = {}
learning_time = 15  # seconds (fast for hackathon)

def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}")

def restart(service):
    log(f"Starting {service} service...")
    subprocess.Popen(["python", f"services/{service}_service.py"])

def monitor():
    start = time.time()

    while True:
        for name, port in SERVICES.items():
            try:
                r = requests.get(f"http://localhost:{port}/health", timeout=2)
                data = r.json()

                cpu = data["cpu"]
                mem = data["memory_mb"]

                # LEARNING PHASE
                if time.time() - start < learning_time:
                    learning_samples.setdefault(name, []).append((cpu, mem))
                    continue

                # BUILD BASELINE ONCE
                if not baseline:
                    for s, vals in learning_samples.items():
                        cpus = [v[0] for v in vals]
                        mems = [v[1] for v in vals]
                        baseline[s] = {
                            "cpu_max": max(cpus),
                            "mem_max": max(mems)
                        }
                    log(f"BASELINE LEARNED: {baseline}")

                normal = baseline[name]

                # MEMORY LEAK DETECTION
                if mem > normal["mem_max"] * 1.5:
                    log(f"{name} MEMORY LEAK detected")

                    # force crash old service
                    try:
                        requests.get(f"http://localhost:{port}/crash", timeout=1)
                    except:
                        pass

                    time.sleep(2)
                    restart(name)

            except:
                log(f"{name} DOWN - restarting")
                restart(name)

        time.sleep(5)

if __name__ == "__main__":
    threading.Thread(target=monitor).start()
    while True:
        time.sleep(1)
