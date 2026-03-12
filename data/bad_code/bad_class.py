class C:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def a(self):
        return self.x+self.y
    def b(self):
        return self.x-self.y
    def c(self):
        return self.x*self.y
    def d(self):
        return self.x/self.y
o=C(10,5)
print(o.a())
print(o.b())
print(o.c())
print(o.d())
o2=C(20,4)
print(o2.a())
print(o2.b())
print(o2.c())
print(o2.d())
