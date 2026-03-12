
import sqlite3
c=sqlite3.connect('database11.db')
cur=c.cursor()
cur.execute("SELECT * FROM users")
r=cur.fetchall()
for i in r:
    print(i)
c.close()
