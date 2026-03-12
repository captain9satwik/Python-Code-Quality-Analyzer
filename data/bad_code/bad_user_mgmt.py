u=[]
def a(n,e,p):
    u.append({'n':n,'e':e,'p':p})
def b(e):
    for x in u:
        if x['e']==e:
            return x
    return None
def c(e,np):
    for x in u:
        if x['e']==e:
            x['p']=np
            return True
    return False
a('john','j@email.com','pass123')
a('jane','jane@email.com','password')
a('bob','bob@email.com','12345')
print(b('j@email.com'))
c('j@email.com','newpass456')
print(b('j@email.com'))
print(u)
