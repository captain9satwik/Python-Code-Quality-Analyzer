import sqlite3
c=sqlite3.connect('db.db')
cur=c.cursor()
n='john'
e='john@email.com'
cur.execute("INSERT INTO users VALUES ('"+n+"','"+e+"')")
c.commit()
n='jane'
e='jane@email.com'
cur.execute("INSERT INTO users VALUES ('"+n+"','"+e+"')")
c.commit()
s='john'
cur.execute("SELECT * FROM users WHERE name='"+s+"'")
print(cur.fetchall())
c.close()
