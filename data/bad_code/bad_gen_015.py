import sqlite3
c=sqlite3.connect('db_4.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_4")
r=cur.fetchall()
# Generated 14
print(r)
c.close()