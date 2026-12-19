import json 
with open("student.json","r") as file:
    loading = json.load(file)
    name = loading['name'].strip()
    age = loading['age']
    course = loading['course'].strip()
    print(f"Name:{name}")
    print(f"Age:{age}")
    print(f"Course:{course}")
    