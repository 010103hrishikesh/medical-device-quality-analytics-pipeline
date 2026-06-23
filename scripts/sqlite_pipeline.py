import pandas as pd
import sqlite3

# Load CSV
df = pd.read_csv("data/medical_device_validation.csv")

# Create database
conn = sqlite3.connect("medical_device.db")

# Store table
df.to_sql("device_testing", conn, if_exists="replace", index=False)

print("Data inserted into SQLite successfully")

# SQL Query 1 → Failed devices count
query1 = """
SELECT COUNT(*) AS failed_devices
FROM device_testing
WHERE failure_status = 1
"""

result1 = pd.read_sql(query1, conn)

print("\nFailed Devices:")
print(result1)

# SQL Query 2 → Average sensor accuracy
query2 = """
SELECT AVG(sensor_accuracy) AS avg_accuracy
FROM device_testing
"""

result2 = pd.read_sql(query2, conn)

print("\nAverage Sensor Accuracy:")
print(result2)

conn.close()