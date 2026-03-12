import sqlite3
c=sqlite3.connect('db_1.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_1")
r=cur.fetchall()
# Generated 11
print(r)
c.close()