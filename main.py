import os
import json
import getpass
from crypto_engine import CryptoEngine
from generator import generate_secure_password

VAULT_FILE = 'my_vault.json'
crypto = CryptoEngine()

def save_vault(data, master_password):
    encrypted_blob = crypto.encrypt(data, master_password)
    with open(VAULT_FILE, 'w') as f:
        json.dump(encrypted_blob, f, indent=4)
    print("\n[+] Vault encrypted and saved successfully.")

def load_vault(master_password):
    if not os.path.exists(VAULT_FILE):
        return {} # Return empty dict if no vault exists yet
    
    with open(VAULT_FILE, 'r') as f:
        encrypted_blob = json.load(f)
        
    return crypto.decrypt(encrypted_blob, master_password)

def main():
    print("=== Zero-Knowledge Password Manager ===")
    
    # Authenticate / Open Vault
    if os.path.exists(VAULT_FILE):
        print("Locked Vault found.")
        master_password = getpass.getpass("Enter Master Password to unlock: ")
        try:
            vault_data = load_vault(master_password)
            print("Access Granted!")
        except ValueError:
            print("ERROR: Access Denied. Wrong password or corrupted file.")
            return
    else:
        print("No vault found. Creating a new one.")
        master_password = getpass.getpass("Set a new Master Password: ")
        confirm = getpass.getpass("Confirm Master Password: ")
        if master_password != confirm:
            print("Passwords do not match!")
            return
        vault_data = {}

    while True:
        print("\n--- MENU ---")
        print("1. Add New Password")
        print("2. Retrieve Password")
        print("3. Generate Secure Password")
        print("4. Save & Exit")
        
        choice = input("Select option: ")
        
        if choice == '1':
            service = input("Service Name (e.g., Netflix): ")
            username = input("Username: ")
            
            gen_choice = input("Generate random password? (y/n): ")
            if gen_choice.lower() == 'y':
                password = generate_secure_password()
                print(f"Generated Password: {password}")
            else:
                password = getpass.getpass("Enter Password: ")
            
            vault_data[service] = {'username': username, 'password': password}
            print(f"Entry for '{service}' added (in memory).")
            
        elif choice == '2':
            service = input("Enter Service Name to search: ")
            if service in vault_data:
                entry = vault_data[service]
                print(f"\nService: {service}")
                print(f"Username: {entry['username']}")
                print(f"Password: {entry['password']}")
            else:
                print("Service not found.")
                
        elif choice == '3':
            length = int(input("Enter length (default 16): ") or 16)
            print(f"Random Password: {generate_secure_password(length)}")
            
        elif choice == '4':
            save_vault(vault_data, master_password)
            print("Exiting...")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()