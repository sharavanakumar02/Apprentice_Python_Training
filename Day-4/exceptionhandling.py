n=int(input("Enter a number: "))
try:
    result=100/n
    print(f"result:{result}")
except Exception as e:
    print(f"An exception occurred: {e}")
    result=0
    print(f"result:{result}")
else:

    print("No exception occurred")
finally:
    print("Execution completed")