import sqlite3
from werkzeug.security import generate_password_hash

DATABASE_NAME = 'users.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def create_users_table():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            full_name TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def create_user(username, password, email, full_name, role):
    conn = get_db_connection()
    hashed_password = generate_password_hash(password)
    try:
        conn.execute(
            'INSERT INTO users (username, password, email, full_name, role) VALUES (?, ?, ?, ?, ?)',
            (username, hashed_password, email, full_name, role)
        )
        conn.commit()
    except sqlite3.IntegrityError as e:
        conn.close()
        raise ValueError(f"User with username '{username}' or email '{email}' already exists.") from e
    finally:
        conn.close()

def get_user_by_username(username):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    conn.close()
    return user

def get_all_users():
    conn = get_db_connection()
    users = conn.execute('SELECT id, username, email, full_name, role FROM users').fetchall()
    conn.close()
    return users

def update_user(username, password, email, full_name, role):
    conn = get_db_connection()
    
    fields_to_update = []
    params = []

    if password:
        hashed_password = generate_password_hash(password)
        fields_to_update.append("password = ?")
        params.append(hashed_password)
    if email:
        fields_to_update.append("email = ?")
        params.append(email)
    if full_name:
        fields_to_update.append("full_name = ?")
        params.append(full_name)
    if role:
        fields_to_update.append("role = ?")
        params.append(role)

    if not fields_to_update:
        return # Nothing to update

    params.append(username)
    
    conn.execute(
        f'UPDATE users SET {", ".join(fields_to_update)} WHERE username = ?',
        tuple(params)
    )
    conn.commit()
    conn.close()


def delete_user(username):
    conn = get_db_connection()
    conn.execute('DELETE FROM users WHERE username = ?', (username,))
    conn.commit()
    conn.close()
