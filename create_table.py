import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv('.env.txt')

def create_user_table():
    try:
        kw = dict(
            host=os.getenv('DB_HOST'),
            port=int(os.getenv('DB_PORT', 3306)),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD', '').strip().strip(',').strip("'\""),
            database=os.getenv('DB_NAME')
        )
        if os.path.isfile('ca.pem'):
            kw['ssl_ca'] = 'ca.pem'
        conn = mysql.connector.connect(**kw)
        cursor = conn.cursor()
        
        # Creating a table for Netflix users
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS netflix_users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                email VARCHAR(255) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("Success: 'netflix_users' table is ready!")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

create_user_table()