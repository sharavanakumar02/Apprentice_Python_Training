import sqlite3
import logging
con=sqlite3.connect("Employee_details.db")
cur=con.cursor()
# cur.execute("create table emp(eid int primary key,ename varchar(50),edept varchar(50),ecity varchar(50),ecost int)")
# with open ('C:\\Users\\Admin\\Downloads\\emp.csv','r') as empobj:
#      empdata=empobj.read().split('\n')
#      for var in empdata:
#           if 'eid' in var:
#                continue
#           y=var.split(',')
#           cur.execute("insert into emp values(?,?,?,?,?)",y)
h=cur.execute("select * from emp")
for row in h:
    logging.basicConfig(filename='employee.log',level=logging.INFO,format='%(asctime)s---%(levelname)s---%(filename)s---%(message)s',filemode='a')
    logging.info(row)
con.commit()
con.close()