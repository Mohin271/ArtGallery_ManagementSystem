import mysql.connector
from mysql.connector import Error

def create_connection():git 
    try:
        connection = mysql.connector.connect(
            host='127.0.0.1',
            user='root',
            password='Mohseen@123',  # 👈 your actual MySQL Workbench password
            database='artgallery',
            port=3306
        )
        if connection.is_connected():
            print("✅ Connected to MySQL database successfully")
        return connection
    except Error as e:
        print(f"❌ Error: {e}")
        return None

# 👇 Add this part to test the connection
if __name__ == "__main__":
    conn = create_connection()
    if conn:
        conn.close()
        print("🔒 Connection closed successfully")
