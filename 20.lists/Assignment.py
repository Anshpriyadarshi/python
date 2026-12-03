# ASSIGNMENT
# #Question 1
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list integer: ")))
# print("First:",num[0],"Second:",num[-1])


# #Question 2
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(input("enter your color: "))
# select=int(input("enter your index: "))
# print(num[select])


# #Question 3
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(input("enter your list items: "))
# print(num[-2])


# #Question 4
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# select=int(input("enter your index: "))
# item=int(input("enter your new item: "))
# num[select]=item
# print(num)


# #Question 5
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# print(num[:3])


# #Question 6
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(input("enter your list items: "))
# print(num[2:])



# #Question 7
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# print(num[::2])


# #Question 8
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(input("enter your list items: "))
# print(num[::-1])


# #Question 9
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# new=int(input("enter your new item: "))
# b=num.append(new)
# print(num)


# #Question 10
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# num1=[]
# length1=int(input("enter your second list length: "))
# for j in range(length1):
#     b=num1.append(int(input("enter your list item: ")))
# print(num+num1)


# #Question 11
# num=[]
# count=0
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# target=int(input("enter your target value: "))
# for j in range(len(num)):
#     if num[j]==target:
#         count+=1
# print(count)


# #Question 12
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# num.sort()
# print(num)   


# #Question 13
# num=[]
# length=int(input("enter your row length: "))
# column=int(input("enter your column length: "))
# for i in range(length):
#     row=[]
#     for j in range(column):
#         a=row.append(int(input("enter your list items: ")))
#     num.append(row)    
# print(num)
# print(num[1][0])