app = 'flask-CRM'
version = 1.0
port = 5001
debugMode = True
status = "active"
wobj=open("r2.log","w")
wobj.write(f"app={app}\nversion={version}\nport={port}\ndebugMode={debugMode}")
wobj.close()
wobj=open("r2.log","a")
wobj.write(f"\nstatus={status}")
wobj.close()