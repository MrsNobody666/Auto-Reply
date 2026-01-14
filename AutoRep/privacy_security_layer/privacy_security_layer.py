from cryptography.fernet import Fernet
import base64, hashlib, json

class PrivacyGuardian:
    def __init__(self, master_key: str):
        self.fernet = Fernet(base64.urlsafe_b64encode(hashlib.sha256(master_key.encode()).digest()))

    def encrypt_sensitive_data(self, data: dict) -> bytes:
        return self.fernet.encrypt(json.dumps(data, default=str).encode())

    def decrypt_sensitive_data(self, encrypted: bytes) -> dict:
        return json.loads(self.fernet.decrypt(encrypted).decode())
