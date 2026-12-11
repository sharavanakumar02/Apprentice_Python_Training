with open("C:\\Users\\Admin\\Downloads\\emp.csv") as fobj:
    data=fobj.readlines()
    for var in data:
        print(var.strip())
pattern=input("enter the pattern: which matches the lines: ")
with open("matchedpattern.log","w") as wobj:
    for var in data:
        if pattern in var:
            wobj.write(var) 
        else:
            continue



