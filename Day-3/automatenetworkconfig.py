# Task-1
# ----------
# 1. Create an empty dict
# 2. read a networks.cfg file - read line by line
#     split each line into multiple values based on =
#     initialize splitted values to dict(Key:value)
# 3. display - dict key:value
# 4. update:
#       onboot=true
#       botoproto=static
#    add:
#      IPADDR=10.20.30.40
#      PREFIX=24
#      DOMAIN=example.com
#      DNS1=122.344.55.55
#      DNS2=333.444.23.44
# 5. display - updated dict
# 6. create a new network config file(ex: new_networks.cfg)
# 7. write updated dict data -> new_networks.cfg file
#                                (INI format) onboot=true
#-------------------------------------------------------------------------
import pprint
with open('config.log','r') as networkobj:
    data=networkobj.readlines()
# print(data)
config={}
for i in data:
    g=i.strip().split("=")
    for j in range(0,len(g)-1):
        config[g[j]]=g[j+1]
     
print(config)
#updating
config['onboot']='true'
config['botoproto']='static'
#adding
config['IPADDR']='10.20.30.40'
config['PREFIX']='24'
config['DOMAIN']='example.com'
config['DNS1']='122.344.55.55'
config['DNS2']='333.444.23.44'
print('after upadations')
pprint.pprint(config)
with open('new_networkConfig.cfg','w') as newfile:
    for key,value in config.items():
        newfile.write(f"{key}={value}\n")
    