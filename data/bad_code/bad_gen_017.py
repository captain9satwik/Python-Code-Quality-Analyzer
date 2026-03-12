import sqlite3
c=sqlite3.connect('db_6.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_6")
r=cur.fetchall()
# Generated 16
print(r)
c.close()