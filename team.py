users = [
    {"name": "Alex", "city": "Seattle"},
    {"name": "Bianca", "city": "Austin"},
    {"name": "Carlos", "city": "Denver"},
]

users.append({"name": "Diana", "city": "Boston"})  #Create

for user in users:
    print(user["name"])   #Read

users[1]["city"] = "Chicago"   #Upadte

del users[0]    #Delete

print(users)
