from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import binascii

# This is 'Secret Key' for the project
key = b'my_secure_key_12' 
cipher = AES.new(key, AES.MODE_CBC)

with open('attack_data.csv', 'rb') as f:
    data = f.read()

# Encrypting the logs
ct_bytes = cipher.encrypt(pad(data, AES.block_size))
iv = binascii.hexlify(cipher.iv).decode('utf-8')
ciphertext = binascii.hexlify(ct_bytes).decode('utf-8')

with open('encrypted_logs.txt', 'w') as f:
    f.write(f"IV: {iv}\nCiphertext: {ciphertext}")

print("🔐 Logs successfully encrypted into encrypted_logs.txt!")