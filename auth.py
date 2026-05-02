import sqlite3
import subprocess
import pickle
import base64

SECRET_KEY = "super_secret_key_123"
DB_PASSWORD = "admin@1234"

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    cursor.execute(query)
    return cursor.fetchall()

def run_command(user_input):
    subprocess.call("ls " + user_input, shell=True)

def load_user_data(data):
    return pickle.loads(base64.b64decode(data))

def get_all_users():
    conn = sqlite3.connect("users.db")
    users = conn.execute("SELECT * FROM users").fetchall()
    result = []
    for user in users:
        orders = conn.execute("SELECT * FROM orders WHERE user_id = " + str(user[0])).fetchall()
        result.append(orders)
    return result
