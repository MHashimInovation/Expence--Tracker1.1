import json
import os
import hashlib
import hmac
import secrets
import getpass

# Project files/folders
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, "users.json")
DATABASE_DIR = os.path.join(BASE_DIR, "Database")
CURRENT_USER_FILE = os.path.join(BASE_DIR, "OTM.txt")

_ITERATIONS = 300_000


def _load_users():
    """Load registered users. Returns an empty dictionary if no database exists."""
    if not os.path.exists(USERS_FILE):
        return {}

    try:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            users = json.load(file)
        if not isinstance(users, dict):
            raise ValueError("users.json must contain a JSON object.")
        return users
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Could not read the user database: {error}")
        return None


def _password_hash(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        _ITERATIONS
    ).hex()


def create_user(email, password):
    """
    Register a user using the same format that INPUT() reads.
    Your Rigester.py can call Login.create_user(email, password).
    Returns True if created, otherwise False.
    """
    email = email.strip().lower()

    if not email or "@" not in email:
        print("Enter a valid email address.")
        return False

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return False

    users = _load_users()
    if users is None:
        return False

    if email in users:
        print("This email is already registered.")
        return False

    salt = secrets.token_bytes(16).hex()
    users[email] = {
        "salt": salt,
        "password_hash": _password_hash(password, salt)
    }

    try:
        with open(USERS_FILE, "w", encoding="utf-8") as file:
            json.dump(users, file, indent=4)
        os.makedirs(os.path.join(DATABASE_DIR, email), exist_ok=True)
        print("Registration successful.")
        return True
    except OSError as error:
        print(f"Could not save the account: {error}")
        return False


def INPUT(check_point=True):
    """
    Login function kept compatible with your existing code:
        Login.INPUT(point)

    Returns True after successful login, otherwise False.
    """
    users = _load_users()
    if users is None:
        return False

    if not users:
        print("No registered accounts found. Please register first.")
        return False

    print("\n========== USER LOGIN ==========")

    try:
        email = input("Enter your email: ").strip().lower()
        password = getpass.getpass("Enter your password: ")

        user = users.get(email)
        if not user:
            print("Invalid email or password.")
            return False

        salt = user.get("salt")
        saved_hash = user.get("password_hash")

        if not salt or not saved_hash:
            print("Account data is invalid. Please contact the administrator.")
            return False

        entered_hash = _password_hash(password, salt)

        if not hmac.compare_digest(entered_hash, saved_hash):
            print("Invalid email or password.")
            return False

        # Keep the logged-in email for the existing expense modules.
        user_folder = os.path.join(DATABASE_DIR, email)
        os.makedirs(user_folder, exist_ok=True)

        with open(CURRENT_USER_FILE, "w", encoding="utf-8") as file:
            file.write(email)

        print(f"\nLogin successful. Welcome, {email}!")
        return True

    except (KeyboardInterrupt, EOFError):
        print("\nLogin cancelled.")
        return False
    except OSError as error:
        print(f"Login could not be completed: {error}")
        return False
