import os
from cryptography.fernet import Fernet

FERNET_KEY = b'uXgW8V6b7V-8K_X9F3gH_kpL8M1nB2vC3xD4eF5gG6h=' 
cipher = Fernet(FERNET_KEY)

def encrypt_data(plain_text: str) -> str:
    if not plain_text:
        return ""
    return cipher.encrypt(plain_text.encode()).decode()

def decrypt_data(encrypted_text: str) -> str:
    if not encrypted_text:
        return ""
    return cipher.decrypt(encrypted_text.encode()).decode()