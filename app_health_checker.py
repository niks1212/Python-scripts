import requests

url = "https://google.com"
try:
    r = requests.get(url, timeout=5)
    if r.status_code == 200:
        print("Application is UP")
    else:
        print("Application is DOWN:", r.status_code)
except:
    print("Application is not reachable")

