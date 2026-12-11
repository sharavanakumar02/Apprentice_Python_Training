# import <module>
# config_Files = <module>.fx()
config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
#
# delete 1st index
# append new config C:\\win32\\f1.cfg
# modify 0th index /etc/hosts
list_config_files= list(config_Files)
del(list_config_files[1])
list_config_files.append("C:\\win32\\f1.cfg")
list_config_files[0] = "/etc/hosts"
config_Files=tuple(list_config_files)
print(config_Files)
