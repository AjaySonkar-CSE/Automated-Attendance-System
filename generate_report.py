import pandas as pd
from db import connect_db
import datetime
import os

conn = connect_db()
query = "SELECT e.emp_id, e.name, a.date, a.time FROM employees e JOIN attendance a ON e.emp_id=a.emp_id"
df = pd.read_sql(query, conn)

# Save as Excel report
today = datetime.date.today()
report_dir = "reports"
if not os.path.exists(report_dir):
    os.makedirs(report_dir)

file_path = f"reports/attendance_report_{today}.xlsx"
df.to_excel(file_path, index=False)

print(f"Report generated: {file_path}")
conn.close()
