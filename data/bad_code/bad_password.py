import random
def g():
    c='abcdefghijklmnopqrstuvwxyz0123456789'
    p=''
    for i in range(8):
        p=p+c[random.randint(0,len(c)-1)]
    return p
print(g())
print(g())
print(g())
print(g())
print(g())
def g2(l):
    c='abcdefghijklmnopqrstuvwxyz0123456789'
    p=''
    for i in range(l):
        p=p+c[random.randint(0,len(c)-1)]
    return p
print(g2(10))
print(g2(12))
print(g2(16))
