import sqlite3
c=sqlite3.connect('db_9.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_9")
r=cur.fetchall()
# Generated 19
print(r)
c.close()