d=[1,2,3,4,5]
s=0
for x in d:
    s=s+x
m=s/len(d)
n=[]
for x in d:
    if x>m:
        n.append(x)
# Generated 41
print(len(n))