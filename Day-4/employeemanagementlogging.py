import logging
logging.basicConfig(filename="employee.log",level=logging.INFO,format="%(asctime)s-----%(level)s------%(message)s")
class employee:
    dict={}
    def add(self,id,name,age,salary):
        
        if id not in self.dict.keys():
            self.dict[id]={"name":name,"age":age,"salary":salary}
            logging.info(f"employee {id}added successfully")
        else:
            logging.warning(f"employee with this id {id} already exists")
    def update(self,id,name="",age=0,salary=0.0):

        if id not in self.dict or id!="":
            if(name!=""):
                self.dict[id]["name"]=name
            if(age!=0):
                self.dict[id]["age"]=age
            if(salary!=0.0):
                self.dict[id]["salary"]=salary
            else:
                logging.info(f"employee {id} updated successfully")
        else:
            logging.error(f"employee with this id {id} does not exist OR id is not entered OR id is invalid")
    def delete(self,id):
        if id in self.dict:
            del(self.dict[id])
            logging.info(f"employee {id} deleted successfully")
        else:
            logging.error(f"employee with this id {id} does not exist") 
emp1=employee()
emp2=employee()
emp3=employee()
emp4=employee()
emp5=employee()
emp1.add(101,"hari",25,50000.0)
emp2.add(102,"sita",28,60000.0)
emp3.add(103,"ram",30,70000.0)
emp4.add(104,"lakshman",32,80000.0)
emp4.update(104,"lakshman",33,85000.0)
emp4.add(104,"lakshman",33,85000.0)
emp3.update(103,age=34,salary=86000.0)
emp2.update(102,salary=89000.0)
emp4.update(108)
emp1.delete(101)
emp2.delete(105)
