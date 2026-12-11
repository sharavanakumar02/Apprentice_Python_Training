class pc:
    productid=678
class laptop(pc):
    productid=123
    var=pc.productid
l1=laptop()
#these two print provides same o/p
print(l1.productid)
# print(l1.productid)
print(l1.var)
