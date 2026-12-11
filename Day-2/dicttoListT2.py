#dictoflist
d1={'osname':['linux','windows','unix'],'vm.cfg':['/etc/f1','/etc/f2','/etc/f3'],'IpAddress':['192.168.1.1','192.168.1.2','192.168.1.3'],'portNumber':[22,23,24]}
d1['osname'].append('macos')
d1['osname'].pop()
for key in d1:
    print(key, d1[key])

#listof dict
l1=[{'osname':'linux','vm.cfg':'/etc/f1','IpAddress':'192.168.1.1','portNumber':22},
    {'osname':'windows','vm.cfg':'/etc/f2','IpAddress':'192.168.1.2','portNumber':23},
    {'osname':'unix','vm.cfg':'/etc/f3','IpAddress':'192.168.1.3','portNumber':24}]
l1.append({'osname':'macos','vm.cfg':'/etc/f4','IpAddress':'192.168.1.4','portNumber':25})
for item in l1:
    print(item)
d={}
d['K1']=[{'K1':['url1','url2','url3','url4'],'K2':{'K1':['D1','D2']}}]
d['K2']=100
d['K3']={'K1':{'K1':{'K1':['bash','ksh']}}}
print(d)
import pprint
pprint.pprint(d)