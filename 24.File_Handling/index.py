import json
with open('student.json','r',encoding='utf-8') as file:
    student = json.load(file)
print(student['name'])
print(student['language'])
print(student['id'])
print(student['bio'])
print(student['version'])