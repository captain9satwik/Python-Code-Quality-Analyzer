
l=[7,8,9,10,11,12,13,14]
n=[]
for x in l:
    if x>16 and x<56:
        n.append(x*8)
print(sum(n))
