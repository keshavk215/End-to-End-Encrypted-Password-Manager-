# End-to-End Encrypted Password Manager

## 📌 Project Overview

A secure, local-first CLI password manager that prioritizes security and privacy. Unlike cloud managers, this application utilizes a  **Zero-Knowledge Architecture** , meaning the master password is never stored or transmitted. The vault is encrypted entirely on the client side using military-grade standards.

## 🚀 Key Security Features

* **Zero-Knowledge Architecture:** The application does not know your master password. It is only used in memory to derive the encryption key and then immediately discarded.
* **Argon2id Key Derivation:** To protect against Brute-Force and Rainbow Table attacks, the master password is hashed using **Argon2id** (memory-hard function) with 64MB memory cost to derive the AES key.
* **AES-256-GCM Encryption:** The vault contents are secured using **AES-256** in  **Galois/Counter Mode (GCM)** . This provides both confidentiality (data is unreadable) and integrity (tampering is detected).
* **Cryptographically Secure Randomness:** Uses Python's `secrets` module (OS entropy) instead of `random` (pseudo-random) for password generation.

## 🛠️ Tech Stack

* **Language:** Python
* **Cryptography:** `cryptography` library (libsodium bindings)
* **Algorithms:** Argon2id, AES-256-GCM, SHA-256

## ⚙️ How to Run

1. **Install Dependencies**
   ```
   pip install cryptography
   ```
2. **Run the Application**
   ```
   python main.py
   ```
3. **Usage**
   * **First Run:** Set a Master Password.
   * **Subsequent Runs:** Enter the password to decrypt the vault.
   * **Data Storage:** All data is saved in `my_vault.json`. You can inspect this file to see that it contains only unreadable ciphertext, salt, and nonce.

## ⚠️ Note

If you lose your Master Password, your data is  **permanently lost** . There is no "Forgot Password" feature, as that would constitute a backdoor in the encryption.
