def r(f):
    file=open(f,'r')
    d=file.read()
    file.close()
    return d
def w(f,d):
    file=open(f,'w')
    file.write(d)
    file.close()
c=r('input.txt')
lines=c.split('\n')
for l in lines:
    print(l)
w('output.txt',c)
