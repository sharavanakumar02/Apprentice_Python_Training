loginname=input("Enter your login name: ")
if(loginname=="admin" or loginname=="root"):
    portnumber=int(input("Enter a port number: "))
    if(portnumber>=5001 and portnumber<=5999):
        appname="CRM" 
    else:
        appname="demoApp"
    print(f"AppName is {appname} and RunningPort number is {portnumber}")
else:
    print("Access denied")