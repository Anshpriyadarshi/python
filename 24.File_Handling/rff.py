# #Read's the line.
# file = open("hey.py", "r",encoding="utf-8")
# print(file.readline())

# #Read's the full code.
# file = open("hey.py", "r",encoding="utf-8")
# print(file.read())

# # new
# with open("hey.py", "w", encoding="utf-8") as file:
#     print(file.write("Hello"))

# with open("hey.py", "x", encoding="utf-8") as file:
#     print(file.write("Hello"))

# import csv

# with open('students.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# import csv
# total = 0
# count = 0
# with open('students.csv','r',encoding='utf-8',newline='') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         marks = int(row['marks'])
#         total += marks
#         count += 1
#         if marks >=80:
#             print(row['name'])
# print('Total:',total)
# if count > 0:
#     print('Average:',total/count)
# else:
#     print('no student record')

# import json 
# student = {'name': 'Ansh', 'marks': 78, 'passed': True}
# with open("result.json","w",encoding="utf-8") as file:
#     json.dump(student,file,indent=4,ensure_ascii=False)

