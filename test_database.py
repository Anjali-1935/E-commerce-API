from database import get_connection

try:
    connection = get_connection()

    print("SQLite Database Connected Successfully!")

    cursor = connection.cursor()

    cursor.execute("SELECT sqlite_version()")

    result = cursor.fetchone()

    print("SQLite Version:", result[0])

    cursor.close()
    connection.close()

except Exception as e:
    print("Database Connection Failed:", e)