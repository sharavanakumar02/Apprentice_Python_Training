import time,pandas as pd
class cisco:
    def __init__(self,vendor_Id,vendor_Name,products_to_test,location):
        self.vendor_Id=vendor_Id
        self.vendor_Name=vendor_Name
        self.products_to_test=products_to_test
        self.location=location
        print("Vendor enrolled:",self.vendor_Name)
    def billing(self,amount,result):
        products_tested=self.products_to_test
        with open('product.log','a') as log:
            l=[]
            l.append(f"{self.vendor_Name} \n tested :{products_tested} products \n Amount: {amount} \n Result: {result} \n Time: {time.ctime()}\n")
            log.writelines(l)
        print(f"Billing recorded for {self.vendor_Name}: {products_tested} products tested, Amount: {amount}, Result: {result}, Time: {time.ctime()}")
vendor1=cisco(101,"Cognizant","router,switch","New York")
vendor2=cisco(102,"HCL","hub","Los Angeles")
vendor3=cisco(103,"TCS","firewall","Chicago")
vendor1.billing(2000,"success")
vendor2.billing(1500,"success")
vendor3.billing(3000,"failure")
# df=pd.read_csv('product.log')
# print(df)