import sqlite3
c=sqlite3.connect('db_7.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_7")
r=cur.fetchall()
# Generated 17
print(r)
c.close()