import sqlite3
c=sqlite3.connect('db_3.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_3")
r=cur.fetchall()
# Generated 13
print(r)
c.close()