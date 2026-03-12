x=[2,3,4,5,6,11,21,31]
y=[]
for z in x:
    if z>6 and z<26:
        y.append(z*3)
# Generated 31
print(sum(y))