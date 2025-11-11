
# import base64
# import os
# from cryptography.fernet import Fernet
# from pathlib import Path

# def generate_key():
#     """Generate a valid 32-byte Base64-encoded key for encryption."""
#     return Fernet.generate_key().decode()

# def validate_and_encode_key(key):
#     """Ensure the key is 32 bytes and Base64-encoded."""
#     try:
#         decoded_key = base64.urlsafe_b64decode(key)
#         if len(decoded_key) == 32:
#             return key  # Key is already valid
#         else:
#             raise ValueError("Invalid key: The key must be exactly 32 bytes after decoding.")
#     except Exception as e:
#         raise ValueError(f"Invalid key: {str(e)}")

# def encrypt_text(text, key):
#     """Encrypt a given text using a valid key."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
#     return cipher.encrypt(text.encode()).decode()

# def decrypt_text(encrypted_text, key):
#     """Decrypt a given text using a valid key."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
#     return cipher.decrypt(encrypted_text.encode()).decode()

# def encrypt_file(file_path, key):
#     """Encrypt a file and save it with '.enc' extension."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
#     with open(file_path, 'rb') as f:
#         encrypted_data = cipher.encrypt(f.read())
#     encrypted_file_path = file_path + ".enc"
#     with open(encrypted_file_path, 'wb') as f:
#         f.write(encrypted_data)
#     return encrypted_file_path

# def decrypt_file(encrypted_file_path, key):
#     """Decrypt a file and restore the original filename."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
#     with open(encrypted_file_path, 'rb') as f:
#         decrypted_data = cipher.decrypt(f.read())
#     if encrypted_file_path.endswith(".enc"):
#         original_file_path = encrypted_file_path[:-4]
#     else:
#         original_file_path = encrypted_file_path.replace("_decrypted", "")
#     with open(original_file_path, 'wb') as f:
#         f.write(decrypted_data)
#     return original_file_path

# def encrypt_folder(folder_path, key):
#     """
#     Encrypt all files in a folder and save them in a new folder with '.enc' suffix.
#     """
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
    
#     # Create a new folder for encrypted files
#     encrypted_folder_path = folder_path + ".enc"
#     os.makedirs(encrypted_folder_path, exist_ok=True)
    
#     # Walk through the folder and encrypt each file
#     for root, _, files in os.walk(folder_path):
#         for file in files:
#             file_path = os.path.join(root, file)
#             relative_path = os.path.relpath(file_path, folder_path)
#             encrypted_file_path = os.path.join(encrypted_folder_path, relative_path)
            
#             # Ensure the directory structure exists
#             os.makedirs(os.path.dirname(encrypted_file_path), exist_ok=True)
            
#             # Encrypt the file
#             with open(file_path, 'rb') as f:
#                 encrypted_data = cipher.encrypt(f.read())
#             with open(encrypted_file_path, 'wb') as f:
#                 f.write(encrypted_data)
    
#     return encrypted_folder_path

# def decrypt_folder(encrypted_folder_path, key):
#     """
#     Decrypt all files in an encrypted folder and save them in a new folder without '.enc' suffix.
#     """
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
    
#     # Create a new folder for decrypted files
#     if encrypted_folder_path.endswith(".enc"):
#         decrypted_folder_path = encrypted_folder_path[:-4]
#     else:
#         decrypted_folder_path = encrypted_folder_path + "_decrypted"
#     os.makedirs(decrypted_folder_path, exist_ok=True)
    
#     # Walk through the encrypted folder and decrypt each file
#     for root, _, files in os.walk(encrypted_folder_path):
#         for file in files:
#             file_path = os.path.join(root, file)
#             relative_path = os.path.relpath(file_path, encrypted_folder_path)
#             decrypted_file_path = os.path.join(decrypted_folder_path, relative_path)
            
#             # Ensure the directory structure exists
#             os.makedirs(os.path.dirname(decrypted_file_path), exist_ok=True)
            
#             # Decrypt the file
#             with open(file_path, 'rb') as f:
#                 decrypted_data = cipher.decrypt(f.read())
#             with open(decrypted_file_path, 'wb') as f:
#                 f.write(decrypted_data)
    
#     return decrypted_folder_path



# import base64
# import os
# from cryptography.fernet import Fernet
# from pathlib import Path
# from django.conf import settings

# def generate_key():
#     """Generate a valid 32-byte Base64-encoded key for encryption."""
#     return Fernet.generate_key().decode()

# def validate_and_encode_key(key):
#     """Ensure the key is 32 bytes and Base64-encoded."""
#     try:
#         decoded_key = base64.urlsafe_b64decode(key)
#         if len(decoded_key) == 32:
#             return key  # Key is already valid
#         else:
#             raise ValueError("Invalid key: The key must be exactly 32 bytes after decoding.")
#     except Exception as e:
#         raise ValueError(f"Invalid key: {str(e)}")

# def encrypt_text(text, key):
#     """Encrypt a given text using a valid key."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
#     return cipher.encrypt(text.encode()).decode()

# def decrypt_text(encrypted_text, key):
#     """Decrypt a given text using a valid key."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
#     return cipher.decrypt(encrypted_text.encode()).decode()

# def encrypt_file(file_path, key):
#     """Encrypt a file and move it to Assets/EncryptedFiles with '.enc' extension."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
    
#     # Read the file content
#     with open(file_path, 'rb') as f:
#         encrypted_data = cipher.encrypt(f.read())
    
#     # Define the destination directory and file name
#     encrypted_dir = os.path.join(settings.MEDIA_ROOT, 'Assets', 'EncryptedFiles')
#     os.makedirs(encrypted_dir, exist_ok=True)  # Create directory if it doesn't exist
#     file_name = os.path.basename(file_path) + '.enc'
#     encrypted_file_path = os.path.join(encrypted_dir, file_name)
    
#     # Write the encrypted data to the new location
#     with open(encrypted_file_path, 'wb') as f:
#         f.write(encrypted_data)
    
#     # Optionally, remove the original file
#     if os.path.exists(file_path):
#         os.remove(file_path)
    
#     return encrypted_file_path

# def decrypt_file(encrypted_file_path, key):
#     """Decrypt a file and restore the original filename."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
    
#     # Read the encrypted file content
#     with open(encrypted_file_path, 'rb') as f:
#         decrypted_data = cipher.decrypt(f.read())
    
#     # Define the decrypted file path (remove '.enc' from the name)
#     if encrypted_file_path.endswith('.enc'):
#         original_file_path = encrypted_file_path[:-4]
#     else:
#         original_file_path = encrypted_file_path.replace('_decrypted', '')
    
#     # Write the decrypted data to the original location
#     with open(original_file_path, 'wb') as f:
#         f.write(decrypted_data)
    
#     return original_file_path

# def encrypt_folder(folder_path, key):
#     """
#     Encrypt all files in a folder and save them in Assets/EncryptedFiles with '.enc' suffix.
#     """
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
    
#     # Define the destination directory for encrypted files
#     encrypted_base_dir = os.path.join(settings.MEDIA_ROOT, 'Assets', 'EncryptedFiles')
#     folder_name = os.path.basename(folder_path)
#     encrypted_folder_path = os.path.join(encrypted_base_dir, folder_name + '.enc')
#     os.makedirs(encrypted_folder_path, exist_ok=True)
    
#     # Walk through the folder and encrypt each file
#     for root, _, files in os.walk(folder_path):
#         for file in files:
#             file_path = os.path.join(root, file)
#             relative_path = os.path.relpath(file_path, folder_path)
#             encrypted_file_path = os.path.join(encrypted_folder_path, relative_path)
            
#             # Ensure the directory structure exists
#             os.makedirs(os.path.dirname(encrypted_file_path), exist_ok=True)
            
#             # Encrypt the file
#             with open(file_path, 'rb') as f:
#                 encrypted_data = cipher.encrypt(f.read())
#             with open(encrypted_file_path, 'wb') as f:
#                 f.write(encrypted_data)
    
#     return encrypted_folder_path

# def decrypt_folder(encrypted_folder_path, key):
#     """
#     Decrypt all files in an encrypted folder and save them in a new folder without '.enc' suffix.
#     """
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
    
#     # Define the decrypted folder path
#     if encrypted_folder_path.endswith('.enc'):
#         decrypted_folder_path = encrypted_folder_path[:-4]
#     else:
#         decrypted_folder_path = encrypted_folder_path + '_decrypted'
#     os.makedirs(decrypted_folder_path, exist_ok=True)
    
#     # Walk through the encrypted folder and decrypt each file
#     for root, _, files in os.walk(encrypted_folder_path):
#         for file in files:
#             file_path = os.path.join(root, file)
#             relative_path = os.path.relpath(file_path, encrypted_folder_path)
#             decrypted_file_path = os.path.join(decrypted_folder_path, relative_path)
            
#             # Ensure the directory structure exists
#             os.makedirs(os.path.dirname(decrypted_file_path), exist_ok=True)
            
#             # Decrypt the file
#             with open(file_path, 'rb') as f:
#                 decrypted_data = cipher.decrypt(f.read())
#             with open(decrypted_file_path, 'wb') as f:
#                 f.write(decrypted_data)
    
#     return decrypted_folder_path



import base64
import os
import uuid
from cryptography.fernet import Fernet
from pathlib import Path
from django.conf import settings
from datetime import datetime

def generate_key():
    """Generate a valid 32-byte Base64-encoded key for encryption."""
    return Fernet.generate_key().decode()

def validate_and_encode_key(key):
    """Ensure the key is 32 bytes and Base64-encoded."""
    try:
        decoded_key = base64.urlsafe_b64decode(key)
        if len(decoded_key) == 32:
            return key  # Key is already valid
        else:
            raise ValueError("Invalid key: The key must be exactly 32 bytes after decoding.")
    except Exception as e:
        raise ValueError(f"Invalid key: {str(e)}")

def encrypt_text(text, key):
    """Encrypt a given text using a valid key."""
    key = validate_and_encode_key(key)
    cipher = Fernet(key.encode())
    return cipher.encrypt(text.encode()).decode()

def decrypt_text(encrypted_text, key):
    """Decrypt a given text using a valid key."""
    key = validate_and_encode_key(key)
    cipher = Fernet(key.encode())
    return cipher.decrypt(encrypted_text.encode()).decode()

def encrypt_file(file_path, key):
    """Encrypt a file and move it to Assets/EncryptedFiles with a unique name and '.enc' extension."""
    key = validate_and_encode_key(key)
    cipher = Fernet(key.encode())
    
    # Read the file content
    with open(file_path, 'rb') as f:
        encrypted_data = cipher.encrypt(f.read())
    
    # Define the destination directory
    encrypted_dir = os.path.join(settings.MEDIA_ROOT, 'Assets', 'EncryptedFiles')
    os.makedirs(encrypted_dir, exist_ok=True)
    
    # Generate a unique file name (e.g., originalname_uuid_timestamp.enc)
    original_name = os.path.splitext(os.path.basename(file_path))[0]  # Remove extension
    unique_id = uuid.uuid4().hex  # Generate a unique identifier
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')  # Add timestamp
    unique_file_name = f"{original_name}_{unique_id}_{timestamp}.enc"
    encrypted_file_path = os.path.join(encrypted_dir, unique_file_name)
    
    # Write the encrypted data to the new location
    with open(encrypted_file_path, 'wb') as f:
        f.write(encrypted_data)
    
    # Optionally, remove the original file
    if os.path.exists(file_path):
        os.remove(file_path)
    
    return encrypted_file_path

# def decrypt_file(encrypted_file_path, key):
#     """Decrypt a file and restore the original filename."""
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
    
#     # Read the encrypted file content
#     with open(encrypted_file_path, 'rb') as f:
#         decrypted_data = cipher.decrypt(f.read())
    
#     # Define the decrypted file path (strip unique suffix and '.enc')
#     original_name = os.path.basename(encrypted_file_path).split('_')[0]  # Extract original name
#     decrypted_file_path = os.path.join(os.path.dirname(encrypted_file_path), f"{original_name}_decrypted")
    
#     # Write the decrypted data to the new location
#     with open(decrypted_file_path, 'wb') as f:
#         f.write(decrypted_data)
    
#     return decrypted_file_path


def decrypt_file(encrypted_file_path, key):
    """
    Decrypt a single encrypted file and move it to Assets/DecryptedFiles 
    with the original file name (excluding UUID and timestamp).
    """
    key = validate_and_encode_key(key)
    cipher = Fernet(key.encode())

    # Read encrypted file content
    with open(encrypted_file_path, 'rb') as f:
        encrypted_data = f.read()
    decrypted_data = cipher.decrypt(encrypted_data)

    # Define the destination directory
    decrypted_dir = os.path.join(settings.MEDIA_ROOT, 'Assets', 'DecryptedFiles')
    os.makedirs(decrypted_dir, exist_ok=True)

    # Extract the original name from encrypted filename
    encrypted_filename = os.path.basename(encrypted_file_path)
    name_parts = encrypted_filename.split('_')
    
    if len(name_parts) < 3:
        original_name = encrypted_filename.replace('.enc', '')
    else:
        original_name = '_'.join(name_parts[:-2])  # Remove UUID and timestamp

    decrypted_file_path = os.path.join(decrypted_dir, original_name)

    # Write decrypted data to new file
    with open(decrypted_file_path, 'wb') as f:
        f.write(decrypted_data)

    # Optionally, remove the encrypted file
    if os.path.exists(encrypted_file_path):
        os.remove(encrypted_file_path)

    return decrypted_file_path


def encrypt_folder(folder_path, key):
    """
    Encrypt all files in a folder and save them in Assets/EncryptedFiles with a unique name and '.enc' suffix.
    """
    key = validate_and_encode_key(key)
    cipher = Fernet(key.encode())
    
    # Define the destination directory for encrypted files
    encrypted_base_dir = os.path.join(settings.MEDIA_ROOT, 'Assets', 'EncryptedFiles')
    folder_name = os.path.basename(folder_path)
    unique_id = uuid.uuid4().hex  # Generate a unique identifier
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')  # Add timestamp
    encrypted_folder_name = f"{folder_name}_{unique_id}_{timestamp}.enc"
    encrypted_folder_path = os.path.join(encrypted_base_dir, encrypted_folder_name)
    os.makedirs(encrypted_folder_path, exist_ok=True)
    
    # Walk through the folder and encrypt each file
    for root, _, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            relative_path = os.path.relpath(file_path, folder_path)
            encrypted_file_path = os.path.join(encrypted_folder_path, relative_path)
            
            # Ensure the directory structure exists
            os.makedirs(os.path.dirname(encrypted_file_path), exist_ok=True)
            
            # Encrypt the file
            with open(file_path, 'rb') as f:
                encrypted_data = cipher.encrypt(f.read())
            with open(encrypted_file_path, 'wb') as f:
                f.write(encrypted_data)
    
    return encrypted_folder_path

# def decrypt_folder(encrypted_folder_path, key):
#     """
#     Decrypt all files in an encrypted folder and save them in a new folder without '.enc' suffix.
#     """
#     key = validate_and_encode_key(key)
#     cipher = Fernet(key.encode())
    
#     # Define the decrypted folder path (strip unique suffix and '.enc')
#     original_name = os.path.basename(encrypted_folder_path).split('_')[0]  # Extract original name
#     decrypted_folder_path = os.path.join(os.path.dirname(encrypted_folder_path), f"{original_name}_decrypted")
#     print (decrypted_folder_path)
#     print ("Hello")
#     os.makedirs(decrypted_folder_path, exist_ok=True)
    
#     # Walk through the encrypted folder and decrypt each file
#     for root, _, files in os.walk(encrypted_folder_path):
#         for file in files:
#             file_path = os.path.join(root, file)
#             relative_path = os.path.relpath(file_path, encrypted_folder_path)
#             decrypted_file_path = os.path.join(decrypted_folder_path, relative_path)
            
#             # Ensure the directory structure exists
#             os.makedirs(os.path.dirname(decrypted_file_path), exist_ok=True)
            
#             # Decrypt the file
#             with open(file_path, 'rb') as f:
#                 decrypted_data = cipher.decrypt(f.read())
#             with open(decrypted_file_path, 'wb') as f:
#                 f.write(decrypted_data)
    
#     return decrypted_folder_path

def decrypt_folder(encrypted_folder_path, key):
    """
    Decrypt all files in a given encrypted folder and save them in Assets/DecryptedFiles
    preserving folder structure with a unique name and timestamp.
    """
    key = validate_and_encode_key(key)
    cipher = Fernet(key.encode())

    # Extract base name of the folder (without .enc suffix)
    base_name = os.path.basename(encrypted_folder_path).replace('.enc', '')
    unique_id = uuid.uuid4().hex
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    decrypted_folder_name = f"{base_name}_{unique_id}_{timestamp}"
    
    decrypted_base_dir = os.path.join(settings.MEDIA_ROOT, 'Assets', 'DecryptedFiles')
    decrypted_folder_path = os.path.join(decrypted_base_dir, decrypted_folder_name)
    os.makedirs(decrypted_folder_path, exist_ok=True)

    # Walk through encrypted folder and decrypt files
    for root, _, files in os.walk(encrypted_folder_path):
        for file in files:
            encrypted_file_path = os.path.join(root, file)
            relative_path = os.path.relpath(encrypted_file_path, encrypted_folder_path)
            decrypted_file_path = os.path.join(decrypted_folder_path, relative_path)
            
            # Ensure destination directory exists
            os.makedirs(os.path.dirname(decrypted_file_path), exist_ok=True)

            # Decrypt the file
            with open(encrypted_file_path, 'rb') as f:
                encrypted_data = f.read()
            decrypted_data = cipher.decrypt(encrypted_data)

            with open(decrypted_file_path, 'wb') as f:
                f.write(decrypted_data)

    return decrypted_folder_path