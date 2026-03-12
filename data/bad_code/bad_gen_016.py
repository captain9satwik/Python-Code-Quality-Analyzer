import sqlite3
c=sqlite3.connect('db_5.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_5")
r=cur.fetchall()
# Generated 15
print(r)
c.close()