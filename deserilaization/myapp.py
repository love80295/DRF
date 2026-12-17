import requests
import json
URL = "http://127.0.0.1:8000/stucreate/"

data = {
    'name' : 'love',
    'roll' : 36,
    'city' : 'mtr'
}
#  this is the python dict , now we have to convert it into json format

json_data = json.dumps(data)

r = requests.post(url=URL , data = json_data)
data = r.json()
print(data)