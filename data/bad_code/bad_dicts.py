d={'a':1,'b':2,'c':3}
print(d['a'])
print(d['b'])
print(d['c'])
d['d']=4
d['e']=5
d['f']=6
print(d)
for k in d:
    print(k,d[k])
s=0
for k in d:
    s=s+d[k]
print(s)
d2={'x':10,'y':20,'z':30}
print(d2['x'])
print(d2['y'])
print(d2['z'])
s2=0
for k in d2:
    s2=s2+d2[k]
print(s2)
