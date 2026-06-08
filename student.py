import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import numpy as np


# Read Excel
df = pd.read_excel(
    r"C:\Users\hp\Documents\Before 3rd year\PythonPrac\ExcelToSql\File1.xlsx"
)

print(df.head())

# Connect database
conn = sqlite3.connect(
    r"C:\Users\hp\Documents\Before 3rd year\PythonPrac\Chinook.db"
)

# Delete old table completely
conn.execute("DROP TABLE IF EXISTS Students")
conn.commit()

# Completely remove old table
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS Students")
conn.commit()

# Create fresh table and insert data
df.to_sql(
    "Students",
    conn,
    if_exists="replace",
    index=False
)

print("Data inserted successfully!")

# Verify data
result = pd.read_sql(
    "SELECT * FROM Students",
    conn
)

print(result)

conn.close()

print(df.columns)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

plt.figure(figsize=(12,6))

plt.plot(
    result["Date"],
    result["Value"],
    marker="o",
    linewidth=3
)

plt.title("Sales Trend Analysis", fontsize=16)
plt.xlabel("Date")
plt.ylabel("Sales Value")

plt.grid(True)

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

x = np.arange(len(result))

z = np.polyfit(x, result["Value"], 1)
p = np.poly1d(z)

plt.figure(figsize=(12,6))

plt.plot(
    result["Date"],
    result["Value"],
    marker="o",
    label="Actual Values"
)

plt.plot(
    result["Date"],
    p(x),
    linestyle="--",
    label="Trend Line"
)

plt.legend()

plt.title("Sales Trend with Trend Line")

plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()

plt.show()