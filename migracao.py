import sqlite3
connect = sqlite3.connect("loja.db")
connect.execute("ALTER TABLE produtos ADD COLUMN estoque INTEGER DEFAULT 0")
connect.commit()
connect.close()