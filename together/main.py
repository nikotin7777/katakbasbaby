import json
with open('together\data.json', 'r') as data:
    a = json.load(data)

a["users"][0]["username"] = "Nikita"

with open('together\data.json', 'w') as data:
    json.dump(a, data, indent=3) # a -- обновленные данны2