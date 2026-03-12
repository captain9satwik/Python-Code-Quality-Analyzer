l=[5,10,15,20,25,30,35,40,45,50]
n=[]
for x in l:
    if x>25:
        n.append(x*2)
print(n)
m=[]
for x in l:
    if x<30:
        m.append(x+10)
print(m)
o=[]
for x in l:
    if x>=15 and x<=40:
        o.append(x-5)
print(o)
print(sum(n))
print(sum(m))
print(sum(o))
print(len(n))
print(len(m))
print(len(o))
