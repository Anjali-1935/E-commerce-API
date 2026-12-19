
from database import get_connection

connection = get_connection()
cursor = connection.cursor()

tables = [
    "customers",
    "categories",
    "products",
    "inventory"
]

for table in tables:
    print("\n---", table.upper(), "---")

    cursor.execute(f"SELECT * FROM {table}")

    rows = cursor.fetchall()

    for row in rows:
        print(dict(row))

cursor.close()
connection.close()
