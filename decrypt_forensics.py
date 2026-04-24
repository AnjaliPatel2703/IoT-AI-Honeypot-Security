from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import base64
import json

SECRET_KEY = b'anjali_secure_32' 

# PASTE YOUR STRINGS HERE
firebase_iv = "FJLsgIkLZTd5QQdhqRoWxA==" 
firebase_payload = "WHukooJ5xQnedGEEjhEqdENUO8BnzuRjiiq6EeAXHQnKmMaMy/970aAGPFipOFTdcSrc/XtytLLiEQqoWxm8lT+vy4CtVG+PyMWLHobbPoZcKiw9xcOt+qMtar4bmpeyf5c/mKU4IdHAnSDzJMkj5HydJ5bPZZDlh1s3nX7woL5uCWRnOQV9UffkZuho7MKtME5ydBOgP1hXKKZV2ztBSw==" 

def decrypt_data(iv_b64, payload_b64):
    try:
        iv = base64.b64decode(iv_b64)
        ciphertext = base64.b64decode(payload_b64)
        
        # DEBUG: Check if payload is a multiple of 16
        if len(ciphertext) % 16 != 0:
            return f"❌ Data Length Error: Received {len(ciphertext)} bytes. Must be a multiple of 16."

        cipher = AES.new(SECRET_KEY, AES.MODE_CBC, iv)
        
        # Try to decrypt
        raw_decrypted = cipher.decrypt(ciphertext)
        
        # Use unpad with 'block_size'
        decrypted_bytes = unpad(raw_decrypted, AES.block_size)
        return json.loads(decrypted_bytes.decode('utf-8'))
        
    except ValueError as ve:
        return f"❌ Padding Error: {ve}. (Check if your SECRET_KEY is correct!)"
    except Exception as e:
        return f"❌ Error: {e}"

result = decrypt_data(firebase_iv, firebase_payload)

print("\n" + "="*40)
print("🔍 FINAL FORENSIC ANALYSIS")
print("="*40)
if isinstance(result, dict):
    print(json.dumps(result, indent=4))
else:
    print(result)
print("="*40)