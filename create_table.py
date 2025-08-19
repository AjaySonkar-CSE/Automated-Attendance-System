from data_base import connect_db

conn = connect_db()
cursor = conn.cursor()

# Employee table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL
)
""")

# Attendance table
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INT PRIMARY KEY AUTO_INCREMENT,
    emp_id INT,
    date DATE,
    time TIME,
    FOREIGN KEY(emp_id) REFERENCES employees(emp_id)
)
""")

print("Tables created successfully!")
conn.commit()
conn.close()
