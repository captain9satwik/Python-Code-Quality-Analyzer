x=[4,5,6,7,8,13,23,33]
y=[]
for z in x:
    if z>8 and z<28:
        y.append(z*5)
# Generated 33
print(sum(y))