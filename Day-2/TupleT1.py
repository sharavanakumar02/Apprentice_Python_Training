records = ('101,raj,sales,pune,1000','102,tom,HR,bglore,2000',
           '103,leo,prod,mumbai,3000','104,shan,sales,hyd,4000',
           '105,bibu,prod,chennai,5000')
#  Given tuple
#  |->Iterate a given tuple
#  |->Display Emp name in title case
#  |->Display Emp working City in Uppercase
#  |->Calculate Sum of emp's cost and display total cost at the end
sum=0
for i in records:
    t=i.split(',')
    emp_id,emp_name,emp_dept,emp_city,emp_cost=t[0],t[1].title(),t[2].upper(),t[3].upper(),int(t[4])
    sum+=emp_cost
    print(f"Emp Name: {emp_name}\n Emp City: {emp_city}\n Emp Cost: {emp_cost}{'-'*10}\n")
print(f"Total Cost:{sum}")
