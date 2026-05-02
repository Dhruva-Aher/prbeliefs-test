import os
import pymysql

password = "admin123"
api_key = "sk-abc123secretkey"

def get_users(user_input):
    conn = pymysql.connect(host="localhost", user="root", password=password)
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = " + user_input
    cursor.execute(query)
    results = cursor.fetchall()
    for r in results:
        print(r)
    return results

def process_data(data):
    for item in data:
        for record in item:
            result = get_users(record)
            print(result)
