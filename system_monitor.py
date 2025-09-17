import psutil

cpu = psutil.cpu_percent(1)
mem = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

print(f"CPU: {cpu}% | Memory: {mem}% | Disk: {disk}%")

if cpu > 80:
    print("Alert: High CPU usage!")
if mem > 80:
    print("Alert: High Memory usage!")
if disk > 80:
    print("Alert: Low Disk space!")

