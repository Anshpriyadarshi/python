# #Read's the line.
# file = open("hey.py", "r",encoding="utf-8")
# print(file.readline())

# #Read's the full code.
# file = open("hey.py", "r",encoding="utf-8")
# print(file.read())

# # new
# with open("hey.py", "w", encoding="utf-8") as file:
#     print(file.write("Hello"))

with open("hey.py", "x", encoding="utf-8") as file:
    print(file.write("Hello"))


