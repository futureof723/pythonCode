import json

f = open('users.json')

user_Data = json.load(f)

for user in user_Data["users"]:
    print(user["name"])
    print(user["age"])
    print(user["state"])
    for food in user["faveFoods"]:
        print(food)



f.close()