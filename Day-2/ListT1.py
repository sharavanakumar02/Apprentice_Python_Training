# Task
# Write a python program:
# Create an empty list and display no.of items using len() ->0
# use - while loop - limit is 5
#        - read a deviceName from <STDIN>
#        - append/add input deviceName to an existing list
# display no.of items ->5
# using for loop - display list of devices one by one.
device_list=[]
i=5
while(i>0):
    #i=5,4,3
    k=input("Enter device name: ")
    if k in device_list:
        #i=3 the condition is true
        print("Device already added, try again.")
        continue
    # this continue skips and again goes to i=3 without decrementing i.
    device_list.append(k)  
    i-=1
    #i=4,3,2
print("List of devices:")
for i in  range(0,len(device_list)):
    print(i,device_list[i])
print(f" no.of items:{len(device_list)}")
