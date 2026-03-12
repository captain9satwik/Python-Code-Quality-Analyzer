import sqlite3
c=sqlite3.connect('db_2.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_2")
r=cur.fetchall()
# Generated 12
print(r)
c.close()