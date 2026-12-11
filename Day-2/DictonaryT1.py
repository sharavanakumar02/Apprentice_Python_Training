devices = [{'id':'R1','name':'routerA','config':'/etc/f1'},
           {'id':'R2','name':'routerB','config':'/etc/f2'},
           {'id':'R3','name':'routerC','config':'/etc/f3'}]

# Q1. determine the devices type
# Q2. display /etc/f2 file
# Q3. modify  /etc/f3 -> /etc/lib/f3.cfg
# Q4. add new key called device_status - initialize bool value
print(type(devices))
print(devices[1]['config'])
devices[2]['config']='/etc/lib/f3.cfg'
for i in range(0,len(devices)):
    devices[i]['device_status']=True
print(devices)
