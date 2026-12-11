class emp:
    name=""
    department=""
    salary=0
    def intialize(self,name,department,salary):
        self.name=name
        self.department=department
        self.salary=salary
        print("enrolled:",self.name)
    def displayinfo(self):
         print(f"{self.name}-----{self.department}-----{self.salary}")
e1=emp()
e1.intialize("john","IT",50000)
e2=emp()
e2.intialize("alice","HR",60000)
e3=emp()
e3.intialize("bob","Finance",70000)
e1.displayinfo()
e2.displayinfo()
e3.displayinfo()    
