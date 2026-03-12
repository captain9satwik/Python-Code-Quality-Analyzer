
d=[10,11,12,13,14]
s=0
for i in d:
    s=s+i
m=s/len(d)
n=[]
for i in d:
    if i>m:
        n.append(i)
print(len(n))
