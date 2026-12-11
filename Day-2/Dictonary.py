# dict - Collection of items - key:value // data
# ----
#  |-> NOT index based
#  |-> mutable
#  |-> dict key must be unique ; value can duplicate
#  |-> {}
#  |-> dictName = {'Key1':Value,'Key2':Value,'Key3':Value}
#                   -----------|------------|------------
#   +-----------------+
#   |  Key   |  Value |
#   +-----------------+
#   |        |        |
#   +--------|--------+
#   |        |        |
#   +-----------------+
#   |        |        |
#   +-----------------+

# os env - dict
# system property data - dict
# webscrabing,online form - dict
# JSON object - dict
# metadata - dict
dict={'Key1':'Value1','Key2':'Value2','Key3':'Value3'}
dict={'eid':1,'ename':'john','esal':5000}
for i in dict:
    print(i, dict[i])
#modification
dict['esal']=7000
# additing new item to the dictionary
dict['status']='active'
print(dict)
# this only returns None 
# del(dict['status'])
#pop returns the removed element
removed_item = dict.pop('status')
print('Removed item:', removed_item)
print(dict)