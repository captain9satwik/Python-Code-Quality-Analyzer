import sqlite3
c=sqlite3.connect('db_8.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_8")
r=cur.fetchall()
# Generated 18
print(r)
c.close()