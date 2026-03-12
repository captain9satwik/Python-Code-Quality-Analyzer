x=[6,7,8,9,10,15,25,35]
y=[]
for z in x:
    if z>10 and z<30:
        y.append(z*7)
# Generated 35
print(sum(y))