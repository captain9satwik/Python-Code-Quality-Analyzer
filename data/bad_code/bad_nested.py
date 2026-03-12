l1=[1,2,3,4,5]
l2=[10,20,30,40,50]
for i in l1:
    for j in l2:
        print(i,j,i+j)
r=[]
for i in l1:
    for j in l2:
        r.append(i*j)
print(r)
s=0
for i in l1:
    for j in l2:
        s=s+i+j
print(s)
c=0
for i in l1:
    for j in l2:
        if i+j>30:
            c=c+1
print(c)
