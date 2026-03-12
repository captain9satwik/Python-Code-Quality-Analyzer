x=[8,9,10,11,12,17,27,37]
y=[]
for z in x:
    if z>12 and z<32:
        y.append(z*9)
# Generated 37
print(sum(y))