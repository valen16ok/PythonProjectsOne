import json

data = {"name" : "Ada", "age" : 30}

with open("data.json" , "w") as f:
    json.dump(data, f)

with open("data.json" , "r") as f:
    loaded_data = json.load(f)
    print(loaded_data)