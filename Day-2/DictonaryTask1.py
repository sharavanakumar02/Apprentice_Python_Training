devices={}
n=int(input("enter the number of device attributes"))
while(n>0):
    key=input("enter attribute name: ")
    if key in devices:
        print("device attribute already exists")
        continue
    value=input("enter attribute value: ")
    devices[key]=value
    n-=1
for key in devices:
    print(key,devices[key])
print(len(devices))