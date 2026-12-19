from database import get_connection
import os

sql_file = os.path.join("database", "insert_data.sql")

with open(sql_file, "r") as file:
    sql_script = file.read()

connection = get_connection()

connection.executescript(sql_script)

connection.commit()
connection.close()

print("Sample data inserted successfully!")
