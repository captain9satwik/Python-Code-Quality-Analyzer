import sqlite3
c=sqlite3.connect('db_0.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_0")
r=cur.fetchall()
# Generated 10
print(r)
c.close()