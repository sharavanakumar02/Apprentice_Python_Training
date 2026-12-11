#write a python program read a productname,productID,cost and dispatch status from <STDIN>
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