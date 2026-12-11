#tuple is immutable,ordered collection of items
t=()
print(type(t))
t=(10)
print(type(t))
t=(10,)
print(type(t))
t=10,20
print(type(t))  
p=10,20,30
#unpacking tuples
v1,v2,v3=p
print(v1)
print(v2)
print(v3)

s="101,Ram,34509.90"
print(type(s))
s_list=s.split(",")
print(type(s_list),s_list)
s_join=",".join(s_list)
print(type(s_join),s_join)
