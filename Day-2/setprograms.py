# set  - Collection of unordered items
# ----
#   |-> is not index based
#   |-> is not key:value pair
#   |-> not allows duplicate item

print(type({}))

s = {'K1','K2',10,20,10,10,10,20,10,10,'K1','V1','K2'}
print(type(s),len(s))
print(s)
print(s.remove('K1'))
print(s.pop())
print(s.discard('K2'))
s1={'K1','K3',30,40}
s2={'K2','K3',20,40}
print(s1.union(s2))
#print(s1|s2)
print(s1.intersection(s2))
#print(s1&s2)
print(s1.difference(s2))
#print(s1-s2)
print(s2.difference(s1))
# print(s2-s1)
print(s1^s2)
#print(s1.symmetric_difference(s2))     
print(s2^s1)