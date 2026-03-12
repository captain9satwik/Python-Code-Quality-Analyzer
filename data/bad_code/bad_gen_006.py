f=open('file_5.txt','r')
d=f.read()
f.close()
l=d.split('\n')
c=0
for x in l:
    c=c+1
# Generated 5
print(c)