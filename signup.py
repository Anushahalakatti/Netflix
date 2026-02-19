import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv('.env.txt')

def register_user(email, password):
    try:
        conn = mysql.connector.connect(
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            database=os.getenv('DB_NAME')
        )
        cursor = conn.cursor()
        
        sql = "INSERT INTO netflix_users (email, password) VALUES (%s, %s)"
        cursor.execute(sql, (email, password))
        conn.commit()
        print(f"User {email} registered successfully!")
        
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

# Test it
if __name__ == "__main__":
    email_input = input("Enter email: ")
    pass_input = input("Enter password: ")
    register_user(email_input, pass_input)