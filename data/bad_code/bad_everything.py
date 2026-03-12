def do_everything(x,y,z):
    r1=x+y
    r2=x-y
    r3=x*y
    r4=x/y
    r5=r1+r2
    r6=r3+r4
    r7=r5*r6
    if r7>100:
        r8=r7-100
    else:
        r8=r7+100
    l=[r1,r2,r3,r4,r5,r6,r7,r8]
    s=0
    for i in l:
        s=s+i
    m=s/len(l)
    f=[]
    for i in l:
        if i>m:
            f.append(i)
    mx=max(f)
    mn=min(f)
    d=mx-mn
    return {'sum':s,'mean':m,'filtered':f,'max':mx,'min':mn,'diff':d,'all':l}

result=do_everything(10,5,3)
print(result)
result2=do_everything(20,10,5)
print(result2)
result3=do_everything(100,50,25)
print(result3)
