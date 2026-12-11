def Atm():
    stored_pin=1234
    attempts=3
    while attempts>0:
        pin=int(input("enter the pin"))
        if(pin==stored_pin):
            break
        attempts-=1
    if attempts!=0:
        print("Access granted")
    else:
        print("Access denied")
    

