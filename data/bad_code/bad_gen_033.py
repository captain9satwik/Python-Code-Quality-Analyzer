x=[3,4,5,6,7,12,22,32]
y=[]
for z in x:
    if z>7 and z<27:
        y.append(z*4)
# Generated 32
print(sum(y))