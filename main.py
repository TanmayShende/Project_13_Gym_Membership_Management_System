import sqlite3

connection = sqlite3.connect(
    "gym.db"
)

cursor = connection.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS members(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        plan TEXT,

        fee INTEGER,

        status TEXT
    )
    """
)

connection.commit()

print(
    "\nGYM MEMBERSHIP MANAGEMENT SYSTEM"
)