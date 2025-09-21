#symmetric encryption using fernet
from cryptography.fernet import Fernet
import hashlib
import os
import sys

def write_key():
   # Generates a key and save it into a file
   key = Fernet.generate_key() #generates a fresh fernet key
   with open("key.key", "wb") as key_file:
        key_file.write(key )

#create a function to load the key for us since the key is unique and will not be generate deach time anything is encrypted
def load_key():
    # Loads the key from the current directory named `key.key`
    return open("key.key", "rb").read()   

#generate and write a new key
if not os.path.exists("key.key"):
    write_key()

#load the previously generated key
key = load_key()

# Ask the user for input type
choice = input("Enter '1' to input a message or '2' to input a file path: ")

if choice == '1':
    message = input("Enter your message: ")
    input_data = message.encode()
elif choice == '2':
    file_path = input("Enter file path: ")
    if not os.path.exists(file_path):
        print("File does not exist.")
        sys.exit(1)
    with open(file_path, 'rb') as file:
        input_data = file.read()
else:
    print("Invalid choice.")
    sys.exit(1)

# Create a SHA-256 hash of the input data
sha256_hash = hashlib.sha256(input_data).hexdigest()
print(f"SHA-256 hash of input: {sha256_hash}")

# Initialize the Fernet class
f = Fernet(key)

# Encrypt the input data with symmetric encryption
encrypted = f.encrypt(input_data)
print(f"\nEncrypted: {encrypted.decode()}")  # Encrypted data in string form

# Decrypt the message
decrypted = f.decrypt(encrypted)

try:
    print(f"\nDecrypted: {decrypted.decode()}")
except UnicodeDecodeError:
    print("\nDecrypted binary data (non-text, showing raw bytes):")
    print(decrypted)

# Hash the decrypted message
decrypted_hash = hashlib.sha256(decrypted).hexdigest()
print(f"\nSHA-256 hash of decrypted: {decrypted_hash}")

#check integrity
if sha256_hash == decrypted_hash:
    print("Integrity Check Passed.")
else:
    print("Integrity Check Failed.")

















































