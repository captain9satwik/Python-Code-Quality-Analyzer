
f=open('file0.txt','r')
d=f.read()
f.close()
l=d.split('\n')
c=0
for i in l:
    c=c+1
print(c)
