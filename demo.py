import time
import requests

def wait_for_payment():
    while True:
        try:
            requests.get("http://localhost:5001/health", timeout=1)
            return
        except:
            print("Waiting for payment service...")
            time.sleep(2)

print("Waiting for services...")
wait_for_payment()

print("Triggering BIG memory leak in payment...")

for i in range(4):
    requests.get("http://localhost:5001/leak")
    time.sleep(1)

print("Done. Watch dashboard.")
