
l=[17,18,19,20,21,22,23,24]
n=[]
for x in l:
    if x>26 and x<66:
        n.append(x*18)
print(sum(n))
