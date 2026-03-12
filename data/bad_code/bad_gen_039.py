x=[9,10,11,12,13,18,28,38]
y=[]
for z in x:
    if z>13 and z<33:
        y.append(z*10)
# Generated 38
print(sum(y))