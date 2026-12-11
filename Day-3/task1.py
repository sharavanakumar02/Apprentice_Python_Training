# findstr/grep command demonstration
# --------------
# 1. open and read input file - line by line
# 2. use membership operator - search a pattern
# 3. display matched pattern lines only - if only style
# -------------------
with open("C:\\Users\\Admin\\Downloads\\emp.csv") as fobj:
    data=fobj.readlines()
    for var in data:
        print(var.strip())
pattern=input("enter the pattern: which matches the lines: ")
l=[]
for var in data:
    if pattern in var:
        l.append(var.strip())
    continue
if(len(l)>0):
    for var in l:
        print(var,end="\n")
else:
    print("No matching lines found.")


