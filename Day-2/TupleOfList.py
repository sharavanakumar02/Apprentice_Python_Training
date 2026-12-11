t=([],[])
t[0].append('a')
t[0].append('b')
t[0].append('c')
t[1].append('d')
t[1].append('e')
t[1].append('f')
t[0][1]='business'
print(t)
#error: cannot assign to tuple element
t[0]=['project']