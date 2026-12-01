import sqlite3
from encryption import encrypt_data, decrypt_data

DATABASE = "sqlshield.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            sensitive_data TEXT
        )
    """)

    # Attack monitoring table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attack_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            input_value TEXT,
            attack_type TEXT,
            risk_level TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_user(username, password_hash, sensitive_data=""):

    conn = get_connection()

    # Encrypt sensitive information before storing
    encrypted_data = encrypt_data(sensitive_data)

    try:

        # Parameterized query protects against SQL injection
        conn.execute(
            """
            INSERT INTO users (username, password_hash, sensitive_data)
            VALUES (?, ?, ?)
            """,
            (username, password_hash, encrypted_data)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def search_user(username):

    conn = get_connection()

    # Parameterized query protects against SQL injection
    cursor = conn.execute(
        """
        SELECT id, username, password_hash, sensitive_data
        FROM users
        WHERE username = ?
        """,
        (username,)
    )

    user = cursor.fetchone()
    conn.close()

    if user:

        # Convert database row into dictionary
        user = dict(user)

        # Decrypt sensitive information after retrieval
        user["sensitive_data"] = decrypt_data(
            user["sensitive_data"]
        )

    return user


def log_attack(input_value, attack_type, risk_level):

    conn = get_connection()

    conn.execute(
        """
        INSERT INTO attack_logs (input_value, attack_type, risk_level)
        VALUES (?, ?, ?)
        """,
        (input_value, attack_type, risk_level)
    )

    conn.commit()
    conn.close()


def get_attack_logs():

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT *
        FROM attack_logs
        ORDER BY timestamp DESC
        """
    )

    logs = cursor.fetchall()
    conn.close()

    return logs