from cryptography.fernet import Fernet

from app.core.config import settings


fernet = Fernet(settings.FERNET_SECRET_KEY.encode())


def encrypt_data(data: str) -> str:
    encrypted_data = fernet.encrypt(data.encode())
    return encrypted_data.decode()


def decrypt_data(encrypted_data: str) -> str:
    decrypted_data = fernet.decrypt(encrypted_data.encode())
    return decrypted_data.decode()
