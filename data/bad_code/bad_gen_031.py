x=[1,2,3,4,5,10,20,30]
y=[]
for z in x:
    if z>5 and z<25:
        y.append(z*2)
# Generated 30
print(sum(y))