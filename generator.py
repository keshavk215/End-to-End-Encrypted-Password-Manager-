import secrets
import string

def generate_secure_password(length=16):
    """
    Generates a cryptographically secure random password.
    """
    # Using the 'secrets' module, instead of 'random'. 
    # 'random' is predictable (Mersenne Twister), 'secrets' uses OS entropy.
    alphabet = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(alphabet) for i in range(length))
    return password