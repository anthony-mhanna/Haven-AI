import sqlite3

con = sqlite3.connect("clients_db.db")
cursor = con.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clients (
   Username TEXT PRIMARY KEY,
   Password TEXT NOT NULL
)""")

con.commit()

con.close()
