class demo:
    def __init__(self):
        print("object created")
    def __del__(self):
        print("object destroyed")
obj=demo()
print("Program is ending")
#this shows entire blueprint of the class
print(demo.__dict__)