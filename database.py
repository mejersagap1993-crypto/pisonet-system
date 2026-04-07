# SQLite Models and Database Management

# This file contains the models for SQLite and manages the database operations.

def connect_to_db(db_name=":memory:"):
    import sqlite3
    connection = sqlite3.connect(db_name)
    return connection


def create_table(connection):
    cursor = connection.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY,
                        name TEXT NOT NULL,
                        email TEXT NOT NULL UNIQUE
                    )''')
    connection.commit()


def add_user(connection, name, email):
    cursor = connection.cursor()
    cursor.execute('''INSERT INTO users (name, email) VALUES (?, ?)''', (name, email))
    connection.commit()


def fetch_users(connection):
    cursor = connection.cursor()
    cursor.execute('''SELECT * FROM users''')
    return cursor.fetchall()

# Example usage:
#if __name__ == "__main__":
#    conn = connect_to_db('example.db')
#    create_table(conn)
#    add_user(conn, 'John Doe', 'john@example.com')
#    users = fetch_users(conn)
#    print(users)
#    conn.close()