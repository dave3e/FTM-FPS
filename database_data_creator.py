import hashlib
import os
import sqlite3

# Locate the database built in DB Browser for SQLite
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ftm_fps.db")


# Open a SQLite connection with foreign keys enabled
def get_db_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.row_factory = sqlite3.Row
    return conn


# Generate a random salt and hash the plaintext password
def hash_password(plain_password: str) -> tuple[str, str]:
    salt_hex = os.urandom(16).hex()
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        plain_password.encode("utf-8"),
        salt_hex,
        100_000,
    ).hex()
    return password_hash, salt_hex

# Populate the users table with test accounts
def seed_database(db_path: str = DB_PATH) -> None:
    conn = get_db_connection(db_path)
    cursor = conn.cursor()

    # Define and insert sample users
    sample_users = [
        ("capt_miller", "InstructorPass123!", "instructor"),
        ("dave_pilot", "StudentPass123!", "Student"),
        ("alex_cadet", "CadetPass123!", "Student"),
    ]

    user_ids = {}
    for username, raw_pw, role in sample_users:
        pw_hash, salt = hash_password(raw_pw)
        cursor.execute(
            "INSERT INTO users (username, password_hash, salt, role) VALUES (?, ?, ?, ?);",
            (username, pw_hash, salt, role),
        )
        user_ids[username] = cursor.lastrowid

    conn.commit()
    conn.close()


if __name__ == "__main__":
    seed_database()