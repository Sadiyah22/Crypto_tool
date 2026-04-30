from cryptography.fernet import Fernet

def generate_key():
    """Generates a key and saves it to a file"""
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("Key generated and saved as 'secret.key'")

def load_key():
    """Loads the key from the current directory"""
    return open("secret.key", "rb").read()

def encrypt_message(message):
    """Encrypts a message"""
    key = load_key()
    f = Fernet(key)
    encoded_message = message.encode()
    encrypted_message = f.encrypt(encoded_message)
    return encrypted_message

def decrypt_message(encrypted_message):
    """Decrypts an encrypted message"""
    key = load_key()
    f = Fernet(key)
    decrypted_message = f.decrypt(encrypted_message)
    return decrypted_message.decode()

# Simple Test
if __name__ == "__main__":
    # 1. Generate key (only do this once)
    generate_key()
    
    # 2. Encrypt
    msg = "This is a secret architecture plan."
    secret = encrypt_message(msg)
    print(f"Encrypted: {secret}")
    
    # 3. Decrypt
    original = decrypt_message(secret)
    print(f"Decrypted: {original}")
