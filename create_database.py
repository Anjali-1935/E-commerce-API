
import sqlite3
import os

from database import get_connection

# Read the SQL file
sql_file = os.path.join("database", "create_tables.sql")

with open(sql_file, "r") as file:
    sql_script = file.read()

# Connect to SQLite
connection = get_connection()

# Execute all table creation statements
connection.executescript(sql_script)

connection.commit()
connection.close()

print("All database tables created successfully!")
