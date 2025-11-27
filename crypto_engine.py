import os
import json
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from cryptography.hazmat.primitives import constant_time

class CryptoEngine:
    def __init__(self):
        # Configuration for Argon2id 
        self.salt_length = 16
        self.key_length = 32 # 32 bytes = 256 bits (AES-256)
        self.memory_cost = 64 * 1024 # 64MB
        self.iterations = 2
        self.parallelism = 2

    def derive_key(self, master_password: str, salt: bytes) -> bytes:
        """
        Derives a 256-bit encryption key from the master password using Argon2id.
        """
        kdf = Argon2id(
            salt=salt,
            length=self.key_length,
            iterations=self.iterations,
            lanes=self.parallelism,
            memory_cost=self.memory_cost,
            ad=None,
            secret=None
        )
        return kdf.derive(master_password.encode('utf-8'))

    def encrypt(self, data: dict, master_password: str) -> dict:
        """
        Encrypts the vault data.
        """
        # 1. Generate a random Salt
        salt = os.urandom(self.salt_length)
        
        # 2. Derive the Encryption Key (Key is NEVER stored!)
        key = self.derive_key(master_password, salt)
        
        # 3. Setup AES-GCM
        aesgcm = AESGCM(key)
        
        # 4. Generate a Nonce (Number used ONCE). 
        nonce = os.urandom(12)
        
        # 5. Serialize data to bytes
        json_data = json.dumps(data).encode('utf-8')
        
        # 6. Encrypt
        ciphertext = aesgcm.encrypt(nonce, json_data, None)
        
        # 7. Return the "Vault Blob"
        # We encode binary data to Base64 to save it as text.
        return {
            'salt': base64.b64encode(salt).decode('utf-8'),
            'nonce': base64.b64encode(nonce).decode('utf-8'),
            'ciphertext': base64.b64encode(ciphertext).decode('utf-8')
        }

    def decrypt(self, vault_blob: dict, master_password: str) -> dict:
        """
        Decrypts the vault data.
        """
        try:
            # 1. Decode Base64 back to bytes
            salt = base64.b64decode(vault_blob['salt'])
            nonce = base64.b64decode(vault_blob['nonce'])
            ciphertext = base64.b64decode(vault_blob['ciphertext'])
            
            # 2. Re-derive the SAME key using the saved Salt + User Input Password
            key = self.derive_key(master_password, salt)
            
            # 3. Decrypt
            aesgcm = AESGCM(key)
            plaintext_bytes = aesgcm.decrypt(nonce, ciphertext, None)
            
            # 4. Convert back to JSON
            return json.loads(plaintext_bytes.decode('utf-8'))
            
        except Exception as e:
            # If the password is wrong, AES-GCM will fail authentication check.
            raise ValueError("Decryption Failed: Invalid Password or Corrupted Vault.")