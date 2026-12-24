import json
#data='{"name":"hardik","age":}'
#result=json.loads(data)
#print(result)

try:
    data='{"name":"hardik","age":"21"}'
    result=json.loads(data)
    print(result)
    print(type(result))
    print(type(data))
except json.JSONDecodeError:
    print("invalid json format ")
