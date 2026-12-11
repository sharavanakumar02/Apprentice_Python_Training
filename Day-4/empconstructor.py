class emp:
    def __init__(self,name,department,salary):
        self.name=name
        self.department=department
        self.salary=salary
        print("enrolled:",self.name)
    def displayinfo(self):
        print(f"{self.name}-----{self.department}-----{self.salary}")
obj1=emp("john","IT",50000)
obj2=emp("arun","sales",45000)
obj3=emp("bob","Finance",70000)
# obj1.displayinfo()
# obj2.displayinfo()
# obj3.displayinfo()
print(type(emp))
print(type(emp("d",56,67)))
print(type(int()))