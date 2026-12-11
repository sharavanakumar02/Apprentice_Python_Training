class emp:
    name=""
    department=""
    salary=""
#object creation
obj1=emp()
#value assignment
obj1.name="john"
obj1.department="IT"
obj1.salary="50000"
obj1.age="30"
obj2=emp()
obj2.name="alice"
obj2.department="HR"
obj2.salary="60000"
obj3=emp()
obj3.name="bob"
obj3.department="Finance"
obj3.salary="70000"
obj4=emp()
obj4.name="eve"
obj4.department="Marketing"
obj4.salary="80000"
# print(f"{obj1.name}-----{obj1.department}-----{obj1.salary}")
# print(f"{obj2.name}-----{obj2.department}-----{obj2.salary}")
# print(f"{obj3.name}-----{obj3.department}-----{obj3.salary}")
# print(f"{obj4.name}-----{obj4.department}-----{obj4.salary}")
print(f"{obj1.age}")
#it raises an error
#print(f"{emp.age}")