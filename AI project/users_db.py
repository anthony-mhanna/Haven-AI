import sqlite3

con = sqlite3.connect("clients_db.db") # Make a connection to the file that contains the database
cursor = con.cursor() # The cursor is simply needed to be able to execute commands on the database

# Command to create user table
cursor.execute("""
   CREATE TABLE IF NOT EXISTS clients(
       Username TEXT PRIMARY KEY,
       Password TEXT NOT NULL
  )""")

con.commit() # Commit to that change

con.close() # Close connection



