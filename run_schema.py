import sqlite3
conn = sqlite3.connect("database/bluestock_mf.db")
conn.execute("PRAGMA foreign_keys = ON")
file = open("database/schema.sql","r")
sql = file.read()
file.close()
conn.executescript(sql)
conn.commit()
conn.close()

print("Database and tables created")