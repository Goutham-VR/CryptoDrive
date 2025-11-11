# Secure Crypt: Django-Based File & Folder Encryption Web App

Secure Crypt is an advanced web application built with Django that enables users to securely encrypt and decrypt text, files, and folders. It is designed for speed, security, and ease of use, making it suitable for both personal and professional data protection needs.

## Features

- **Text Encryption/Decryption:** Securely encrypt and decrypt text using strong symmetric encryption.
- **File Encryption/Decryption:** Upload and process files for encryption or decryption. Encrypted files are stored with a `.enc` extension.
- **Folder Encryption/Decryption:** Upload and process entire folders, preserving directory structure during encryption and decryption.
- **Key Generation:** Generate secure encryption keys directly from the web interface.
- **Steganography:** Hide and extract messages in images (optional feature).
- **User Authentication:** (If enabled) User management and access control.

## Project Structure

- `User/crypto_utils.py` – Core cryptographic logic for text, file, and folder encryption/decryption using Fernet (symmetric encryption).
- `User/views.py` – Django views for handling encryption, decryption, file uploads, downloads, and key generation.
- `User/Templates/User/` – HTML templates for user interface (encryption, decryption, key generation, etc.).
- `db.sqlite3` – SQLite database for user and encryption data.
- `Mainproject/settings.py` – Django project settings.

## Getting Started

### Prerequisites
- Python 3.8+
- Django 5.x
- cryptography

### Installation

1. **Clone the repository:**
   ```sh
   git clone <your-repo-url>
   cd <project-directory>
   ```
2. **Install dependencies:**
   ```sh
   pip install -r req.txt
   ```
3. **Apply migrations:**
   ```sh
   python manage.py migrate
   ```
4. **Run the development server:**
   ```sh
   python manage.py runserver
   ```
5. **Access the app:**
   Open your browser and go to `http://127.0.0.1:8000/`

## Usage

- Navigate to the appropriate page (text, file, or folder encryption).
- Generate or provide an encryption key.
- Upload your file/folder or enter text.
- Download the encrypted or decrypted result.

## Security Notes

- Encryption uses Fernet (symmetric encryption) from the `cryptography` library.
- Keep your encryption keys safe; losing them means you cannot decrypt your data.
- Do not share your keys with untrusted parties.

## License

This project is licensed under the MIT License.

---
**Developed by [Your Name/Team]**
