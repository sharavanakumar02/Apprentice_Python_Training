class product:
    pcost=100.00
    def f1(self,pc):
        print("c:",self.pcost)
        self.pcost=pc
obj1=product()
print("A:",obj1.pcost)
obj2=product()
obj2.f1(200.00)
print("c:",obj2.pcost)