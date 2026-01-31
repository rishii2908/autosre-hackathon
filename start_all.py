import subprocess, time

subprocess.Popen(["python","services/payment_service.py"])
subprocess.Popen(["python","services/user_service.py"])
subprocess.Popen(["python","services/inventory_service.py"])
time.sleep(2)
subprocess.Popen(["python","agent/autosre_agent.py"])
subprocess.Popen(["python","dashboard/dashboard.py"])

print("All services started")
