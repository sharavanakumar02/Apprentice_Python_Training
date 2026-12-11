# Task
# ----
# Write a python program use while loop
#  - initialize a pin Number (ex: pin = 1234)
#  - read a pin Number from <STDIN>
#  - test with input pin and existing pin ->Break ->Success
#
#  - if a 3 attempts are failed - pin is blocked
# --------------------------
count=3
existing_pin=1234
while count>0:
    n=int(input("Enter your pin: "))
    if(n==existing_pin):
        print(f"Success: Pin is matched and count is {count}")
        break
    count-=1
if(count==0):
    print("pin is blocked")