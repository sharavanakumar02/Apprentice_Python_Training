#when we open thw file in write mode it creates a new file if does not exist if it exists it overwrites the file contents
# wobj=open("r1.log","w")
# # 
# # if we comment the below line this it overwrites the file
# wobj.write("this is sample data") 
# wobj.close()

wobj=open("config.log","w")
wobj.write('Type=Ethernet\nInterface=eth0\nonboot=false\nbootproto=none')
wobj.close()
