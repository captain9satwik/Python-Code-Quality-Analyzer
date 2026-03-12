x=[5,6,7,8,9,14,24,34]
y=[]
for z in x:
    if z>9 and z<29:
        y.append(z*6)
# Generated 34
print(sum(y))