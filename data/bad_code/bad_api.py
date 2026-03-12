import requests
b='https://api.example.com'
def g(e):
    r=requests.get(b+e)
    return r.json()
def p(e,d):
    r=requests.post(b+e,json=d)
    return r.json()
u=g('/users/1')
print(u)
u2=g('/users/2')
print(u2)
n={'name':'john','email':'john@email.com'}
r=p('/users',n)
print(r)
n2={'name':'jane','email':'jane@email.com'}
r2=p('/users',n2)
print(r2)
