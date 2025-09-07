# End-to-End Encrypted Password Manager

A secure, local-first command-line password manager built in Python. This application is designed on a **zero-knowledge** principle, meaning the master password is never stored, and all data in the vault is protected with **end-to-end encryption (E2EE)**. Even if the encrypted vault file is compromised, the contents remain cryptographically secure.

## Key Features

- **Zero-Knowledge Architecture**: The master password is the sole key to the vault and is never stored on disk.
- **Strong Key Derivation**: Uses **Argon2id**, a modern, memory-hard hashing function, to derive the encryption key from the master password, protecting against brute-force attacks.
- **Authenticated Encryption**: Employs **AES-256-GCM** to encrypt vault data, which ensures both the confidentiality and integrity of the credentials, protecting against tampering.
- **Secure Password Generation**: Includes a utility for generating cryptographically secure random passwords of specified length and complexity.
- **Command-Line Interface**: A simple and efficient CLI for adding, retrieving, updating, and deleting credentials from the encrypted vault.

## Tech Stack

- **Language**: Python 3
- **Cryptography Libraries**:
  - `cryptography` (for AES-256-GCM)
  - `argon2-cffi` (for Argon2id key derivation)
- **Dependencies**: `pyperclip` (for copying passwords to clipboard)

## Security Architecture

The security of the password manager relies on a robust cryptographic flow:

1. **Key Derivation**: When a user enters their master password, it is combined with a unique, randomly-generated salt (stored alongside the vault). This combination is fed into the Argon2id Key Derivation Function (KDF) to produce a strong 256-bit encryption key. This process is computationally expensive, making brute-force attacks infeasible.
2. **Encryption**: When adding a new entry, the data is encrypted using AES-256 in Galois/Counter Mode (GCM). GCM is an authenticated encryption mode that provides an authentication tag. The encrypted data, a random nonce, and the authentication tag are stored in the vault file.
3. **Decryption**: To read the vault, the user provides the master password, the key is re-derived, and AES-256-GCM is used to decrypt the data. The authentication tag is checked during this process; if the encrypted data has been tampered with in any way, the decryption will fail.

## Setup and Installation (Placeholder)

1. Clone the repository: `git clone <your-repo-link>`
2. Navigate to the directory: `cd password-manager`
3. Install dependencies: `pip install -r requirements.txt`

## Usage (Placeholder)

`python -m pw_manager.main <command> [options]`

**Example Commands:**

- `python -m pw_manager.main add --service "google.com"`
- `python -m pw_manager.main get --service "google.com"`
- `python -m pw_manager.main generate`
