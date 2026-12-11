# Task
# read a n value from <STDIN>
# test - input n value is numerical string ->type cast to int
#                                          -> do simple arithmetic
#                                          -> display result
#                          |->NOT numerical string
#                                  |->input string is not number Type
#
# isdigit()
# ----------//method
# n=input("Enter a number: ")
# s=0
# if (n.isdigit()):
#     s=lambda n:int(n)+100
#     print(s(n))
# else:
#     print("input string is not numeric type")

# whatever you give it takes as print(None) and returns False
if(print('hello')):
    print("This will never execute")
else:
    print("This will always execute")