d=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
s=0
for i in d:
    s=s+i
print(s)
m=s/20
print(m)
n=[]
for i in d:
    if i>m:
        n.append(i)
print(n)
x=0
for i in n:
    x=x+i
print(x)
y=x/len(n)
print(y)
