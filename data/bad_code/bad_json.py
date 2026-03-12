import json
d={'name':'john','age':30}
j=json.dumps(d)
print(j)
d2={'name':'jane','age':25}
j2=json.dumps(d2)
print(j2)
d3={'name':'bob','age':35}
j3=json.dumps(d3)
print(j3)
s='{"name":"alice","age":28}'
d4=json.loads(s)
print(d4)
s2='{"name":"charlie","age":32}'
d5=json.loads(s2)
print(d5)
