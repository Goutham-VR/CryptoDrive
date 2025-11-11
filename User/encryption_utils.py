from cryptography.fernet import Fernet
import os

# Generate one key for your project and store it securely (e.g., in settings)
key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt_file(file_path, encrypted_path):
    with open(file_path, "rb") as f:
        data = f.read()
    encrypted_data = cipher.encrypt(data)
    with open(encrypted_path, "wb") as f:
        f.write(encrypted_data)
    return encrypted_path

def decrypt_file(encrypted_path, output_path):
    with open(encrypted_path, "rb") as f:
        encrypted_data = f.read()
    decrypted_data = cipher.decrypt(encrypted_data)
    with open(output_path, "wb") as f:
        f.write(decrypted_data)
    return output_path

def decrypt_file_with_key(encrypted_path, output_path, key):
    """Decrypt file using a user-provided key."""
    cipher = Fernet(key.encode())  # key from user
    with open(encrypted_path, "rb") as f:
        encrypted_data = f.read()
    decrypted_data = cipher.decrypt(encrypted_data)
    with open(output_path, "wb") as f:
        f.write(decrypted_data)
    return output_path