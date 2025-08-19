import mysql.connector

# MySQL connection function
def connect_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="firstDB",         # apna MySQL username
        password="firstDB", # apna MySQL password
        database="attendance_system"
    )
    return conn
