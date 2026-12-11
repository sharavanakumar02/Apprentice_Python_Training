class pc:
    def __init__(self):
        print("pc")

class laptop(pc):
    def display(self):
        print("laptop")
l1=laptop()
print(l1.display())

