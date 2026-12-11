import json
d={'K1':('D1','D2','D3'),'K2':[10,20,30],'K3':{'K1':'V1','K2':'V2'}}
python_to_json=json.dumps(d,indent=6)
print("Python to JSON:")
print(python_to_json)
json_to_python=json.loads(python_to_json)
print("JSON to Python:")
print(json_to_python)



