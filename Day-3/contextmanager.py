#read mode using context manager
with open("r2.log","r") as fobj:
    data=fobj.read()
    print(data)
#write mode using context manager
with open("r4.log","w") as fobj:
    fobj.write("new line added using context manager\n")
    fobj.write("another new line added using context manager\n")
#reading and writing using context manager
with open("r4.log","r") as read_obj:
    data=read_obj.read()
    with open("r3.log","a") as write_obj:
        write_obj.write(data)
    print("Data has been written to r3.log")