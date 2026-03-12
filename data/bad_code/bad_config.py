c={'db':'C:\\Users\\john\\database.db','log':'C:\\Users\\john\\app.log','temp':'C:\\Users\\john\\temp\\'}
print(c['db'])
print(c['log'])
print(c['temp'])
def g(k):
    return c[k]
def s(k,v):
    c[k]=v
print(g('db'))
s('db','C:\\Users\\john\\newdb.db')
print(g('db'))
s('port',8080)
s('host','localhost')
print(c)
