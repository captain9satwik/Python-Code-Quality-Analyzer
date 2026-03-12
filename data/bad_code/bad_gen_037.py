x=[7,8,9,10,11,16,26,36]
y=[]
for z in x:
    if z>11 and z<31:
        y.append(z*8)
# Generated 36
print(sum(y))