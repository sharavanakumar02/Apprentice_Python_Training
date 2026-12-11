''' This module is the automating  network configuration'''
import pprint
def opening_file(file_path):
    with open(file_path,'r') as networkobj:
        global data
        data=networkobj.readlines()
    return data
def converting_dictonary():
    global config
    config={}
    for i in data:
        g=i.strip().split("=")
    for j in range(0,len(g)-1):
        config[g[j]]=g[j+1]
    return config
    
def updating()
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
    