import requests
u='http://example.com'
r=requests.get(u)
if r.status_code==200:
    print('success')
else:
    print('fail')
u2='http://example.com/page2'
r2=requests.get(u2)
if r2.status_code==200:
    print('success')
else:
    print('fail')
u3='http://example.com/page3'
r3=requests.get(u3)
if r3.status_code==200:
    print('success')
else:
    print('fail')
