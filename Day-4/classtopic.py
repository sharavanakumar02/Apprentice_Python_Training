class cisco:
    productname="router"
    productversion="1.0"
    productid="12345"
print(cisco.productname)
cisco.productname="switch"
print(cisco.productname)
# print(cisco.productcost)
del(cisco.productid)
# print(cisco.productid)
#adding that attribute again
cisco.productid="12345"
print(cisco.productid)