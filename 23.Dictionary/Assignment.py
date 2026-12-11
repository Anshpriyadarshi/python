# #Question 1 
# dict = {"name": "ansh","age":19}
# print(dict)

# #Question 2
# dict = {"name": "Ravi","city": "Pune"}
# city = dict["city"]
# print(city)

# #Question 3
# dict = {"item":"pen","price":10}
# dict["price"] = 15
# print(dict)

# #Question 4
# dict = {"name":"mine"}
# dict["course"] = "python"
# print(dict)

# #Question 5
# color = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# color.pop('green')
# print(color)

# #Question 6.
# sub = {'Math': 90, 'Science': 85, 'English': 88}
# for key, value in sub.items():
#     print(key, value)

# #Question 7.
# dic = {'name': 'Arun', 'age': 20}
# key = 'city'
# print(dic.get(key, 'Unknown'))

# #Question 8.
# items = {'book': 120, 'pen': 15, 'bag': 500}
# print(sum(items.values()))

# #Question 9.
# dic = {'a': 1, 'b': 2}
# dic2 = {'b': 5, 'c': 3}
# print(dic|dic2)

# #Question 10.
# words = ["apple", "pear", "apple", "mango", "pear", "apple"]
# counts = {}
# for word in words:
#     counts[word] = counts.get(word, 0) + 1
# print(counts)

# #Question 11.
# marks = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
# student = max(marks, key=marks.get)
# print(student, marks[student])

# #Question 12.
# marks = {
#     'Asha': {'Math': 90, 'Science': 85},
#     'Ravi': {'Math': 78, 'Science': 92}
# }
# student = 'Ravi'
# subject = 'Science'
# print(marks[student][subject])

# #Question 13.
# dict1 = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
# rev_dict = {}
# for i in dict1:
#     rev_dict[dict1[i]] = i
# print(rev_dict)

# #Question 14.
# dict1 = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# minimum_price = 45
# for key in dict1:
#     if dict1[key] >= minimum_price:
#         print(key)

# #Question 15.
# dict = {}
# dict1 = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# for key in dict1:
#     for name in dict1[key]:
#         if name not in dict:
#             dict[name]=[]
#         dict[name].append(key)
# for key, value in sorted(dict.items()):
#     print(f"{key}:{",".join(value)}")

