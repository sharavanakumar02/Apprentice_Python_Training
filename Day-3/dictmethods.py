d={'K1':'V1','K2':'V2','K3':'V3'}
print(d.keys())
print(d.values())
print(d.items())
for i in d:
    print(i,end=" ")
d.setdefault('k4','v4')
d['k5']='v5'
print(d)
print(d.get('k1'))
print(d.get('k1'))