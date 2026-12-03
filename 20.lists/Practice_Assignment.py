# #Question 1
# numbers = [10,20,30,40,50]
# print(numbers[0])
# print(numbers[4])

# #Question 2
# numbers = [1,2,3,4,5]
# numbers[1] = 30
# print(numbers)

# #Question 3
# numbers = [10, 20, 30, 40]
# for number in numbers:
#     print(number)

# #Question 4
# numbers = [10,20,30,40]
# numbers.append(50)
# numbers.insert(3,55)
# numbers.extend([70,80])
# print(numbers)

# #Question 5
# numbers = [10,20,30,40,50]
# numbers.remove(30)
# last_value = numbers.pop()
# print(numbers)

# #Question 6
# my_list = [1, 2, 3, 4, 5]
# value_to_check = 3
# if value_to_check in my_list:
#     print(f"{value_to_check} exists in the list.")
# else:
#     print(f"{value_to_check} does not exist in the list.")

# #Question 7
# numbers = [10, 20, 30, 40, 50, 60]
# length_of_numbers = len(numbers)
# print(length_of_numbers)

# #Question 8
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# first_five_elements = numbers[:5]
# print(first_five_elements)

# #Question 9
# num=[4,5,6,7,8,9,10,11,12,13]
# print(num[::2])

# #Question 10
# num=[4,5,6,7,8,9,10,11,12,13]
# a=num[::-1]
# print(a)
# print(num)

# #Question 11
# mat=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# print(mat[1][1])

# #Question 12
# mat=[
#     [1,2,7],
#     [3,4,9],
#     [10,11,12]
# ]
# for i in range(len(mat)):
#     for j in range(3):
#        print(mat[i][j],end=" ")
#     print()

# #Question 13
# mat=[
#     [2,4],
#     [6,8]
# ]

# for i in range(len(mat)):
#     add=0
#     for j in range(len(mat[i])):
#         add+=mat[i][j]
#     print(add)