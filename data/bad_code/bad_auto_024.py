
x=123
y=223
z=323
def a():
    global x,y,z
    x=x+33
    y=y*2
    z=z-73
a()
print(x,y,z)
