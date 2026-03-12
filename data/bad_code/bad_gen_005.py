f=open('file_4.txt','r')
d=f.read()
f.close()
l=d.split('\n')
c=0
for x in l:
    c=c+1
# Generated 4
print(c)