def v(e):
    if '@' in e and '.' in e:
        p=e.split('@')
        if len(p)==2:
            d=p[1].split('.')
            if len(d)>=2:
                return True
    return False
print(v('test@email.com'))
print(v('bad.email'))
print(v('another@test.co.uk'))
print(v('@nodomain.com'))
print(v('noatsign.com'))
e=['test@email.com','bad','good@domain.org','invalid@','@invalid.com']
for x in e:
    print(x,v(x))
