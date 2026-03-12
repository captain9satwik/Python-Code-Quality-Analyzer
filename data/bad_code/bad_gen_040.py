x=[10,11,12,13,14,19,29,39]
y=[]
for z in x:
    if z>14 and z<34:
        y.append(z*11)
# Generated 39
print(sum(y))