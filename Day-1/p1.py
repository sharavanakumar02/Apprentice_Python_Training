1.
print("Hello, world!")
""" 
-> 1.procedure style code- step by step instructions
->2.object oriented style- using classes and objects
->3.functional style- using functions to organize code and in less number of  lines instead of more lines."""
example=1
# 4 methods for printing the example variable formatting
print("This is an example of procedure style code.",example)
print("End of procedure style code example:%s" % example)
print('procedure style code example completed'.format(example))
print(f"Procedure style code example finished.{example}")

2.
pname="STM32"
pId='S1'
pcost=5999.45
pstatus=True
print("Product Name:", pname)
print("Product ID:%s" % pId)
print(f"Product Cost:{pcost}")
print("Product Status:{}".format(pstatus))

3.
pname="Cisco Webex"
pId='C1'
pcost=2999.99
pstatus=True
mirror_casting=True
print(f""" productname:{pname}
---------------------------
{pname} ID is:{pId}
--------------------------
{pname} cost is:{pcost}
--------------------------
{pname} status is:{pstatus}
--------------------------
{pname} mirror casting is:{mirror_casting}
--------------------------
""")
#4.Type_casting
n=90
print(type(n))
print(bool(0),bool(0.0),bool(),bool(None))
print(bool(-1),bool(1))

#5.write a python program read a productname,productID,cost and dispatch status from <STDIN>
#use print()-display product details to monitor.
productname=input("Enter product name: ")
productid=int(input("Enter product ID: "))
productcost=float(input("Enter product cost: "))
dispatchstatus=bool(input("Enter product status (True/False): "))
# Multi-line String for displaying product details
print(f"""Product Name: {productname}
---------------------------------
{productname} ID: {productid}
---------------------------------
{productname} cost is: {productcost}
---------------------------------
{productname} dispatch status is: {dispatchstatus}
""")
