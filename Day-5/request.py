import requests
import json
r=requests.get('https://api.github.com/users/hadley/orgs')
webpage=r.json()
with open('response.json', 'w') as fobj:
     json.dump(webpage, fobj, indent=4)