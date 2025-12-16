import sqlite3
from datetime import datetime, timedelta

# Create database
conn = sqlite3.connect("poc.db")
cur = conn.cursor()

# Create tables
with open("schema.sql", "r") as f:
    cur.executescript(f.read())

# Insert sample products
cur.execute("INSERT INTO products VALUES (1, 'Laptop', 50000)")
cur.execute("INSERT INTO products VALUES (2, 'Phone', 20000)")

# Insert orders
now = datetime.now()
cur.execute(
    "INSERT INTO orders VALUES (1, 1, 2, 'completed', ?)",
    (now - timedelta(minutes=30),)
)
cur.execute(
    "INSERT INTO orders VALUES (2, 2, 1, 'pending', ?)",
    (now - timedelta(hours=2),)
)

# Insert shipments
cur.execute(
    "INSERT INTO shipments VALUES (1, 1, 'shipped', 1)"
)

# Insert inventory
cur.execute(
    "INSERT INTO inventory VALUES (1, 10)"
)
cur.execute(
    "INSERT INTO inventory VALUES (2, 5)"
)

conn.commit()
conn.close()

print("Database created successfully!")
