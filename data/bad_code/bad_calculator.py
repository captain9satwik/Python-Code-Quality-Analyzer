def c(a,b,o):
    if o==1:
        return a+b
    elif o==2:
        return a-b
    elif o==3:
        return a*b
    elif o==4:
        return a/b
    else:
        return 0

x=10
y=5
print(c(x,y,1))
print(c(x,y,2))
print(c(x,y,3))
print(c(x,y,4))
z=c(100,50,1)
print(z)
a=c(200,100,2)
print(a)
b=c(50,2,3)
print(b)
