# List Tuple Dict set and MD
# File Handling

pname = 'Laptop'
pcost = 59999.45
pid = 123
pstatus = True
# -------------- initialization
prod_info = ['Laptop',59999.45,123,True]
print(type(prod_info))
print(len(prod_info))
for i in prod_info:
    print(i)
# List - Collection of different types of value
# -----  [] , index based , slicing , mutable(add/modify/delete)
# ListName = [list of items]

# list is mutuable
# to modify an existing item
# ListName[index] = new_value
# del always returns None and removes the item from the list
del(prod_info[0])
print(prod_info)
#adding elements in list
# 1.append element at last
prod_info.append('New Item')
print(prod_info)
# 2.insert element at specific index
prod_info.insert(1,'Inserted Item')
print(prod_info)
#3. direct assignment  with index - we lose the element at specified index if it already exists
prod_info[1] = 'Modified Item' 
print(prod_info)
prod_info.insert(1,'removed item')
print(prod_info)
