import sqlite3
import os

DATABASE = os.path.join("database", "ecommerce.db")


def get_connection():

    os.makedirs("database", exist_ok=True)

    connection = sqlite3.connect(DATABASE)

    connection.row_factory = sqlite3.Row

    return connection