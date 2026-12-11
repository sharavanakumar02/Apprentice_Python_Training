import sqlite3
con=sqlite3.connect('employee.db')
cur=con.cursor()
# cur.execute('create table employ(id int primary key,ename varchar(50),ecity varchar(50))')
# cur.execute("insert into employ values(1,'John','New York')")
# cur.execute("insert into employ values(2,'Alice','Los Angeles')")
# cur.execute("insert into employ values(3,'Bob','Chicago')")
# cur.execute("insert into employ values(4,'Eve','San Francisco')")
# cur.execute("insert into employ values(5,'Charlie','Houston')")
cur.execute("select * from employ")
with open('employee.txt', 'w') as f:    
    for var in cur:
        f.write(str(var) + '\n')
con.commit()
con.close() 

