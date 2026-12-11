# File Handling
# ---------------
# Keyboard <STDIN> -<-- input()---- python ----- print()-->- Monitor(STDOUT)
#                                -------------
#                                    | read/write
#                                    |
#                                  storage(FILE)

# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# 2. Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE
#
# 3. Reading data from <file1> ->python ->create/write data to file2
# --------------------------------------------------------------------
fobj= open("C:\\Users\\Admin\\Downloads\\emp.csv")
#or
# fobj= open("C:\\Users\\Admin\\Downloads\\emp.csv","r")
#print(fobj.read())
print(fobj.readlines())
fobj.close()