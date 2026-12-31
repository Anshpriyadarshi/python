# # Q1
# num = input("Enter the Sentence:~")
# count = 0 
# for i in num:
#     if i.isalpha():
#         count += 1
# print(count)

# a = input("Enter the alphabets:~")
# count = 0 
# for i in a:
#     if i.isalpha():
#         count += 1
# print(count)

# # Q2
# words = input("Enter the Sentence:~")
# digits = 0
# spaces = 0
# for word in words:
#     if word.isdigit():
#         digits += 1
#     elif word == " ":
#         spaces += 1

# print("Digits =",digits)
# print("Spaces =",spaces)

# s = input("Enter the string:~")
# digit = 0
# spaces = 0
# for i in s:
#     if i.isdigit():
#         digit += 1
#     elif i.isspace():
#         spaces += 1
# print("digit=",digit)
# print("spaces=",spaces)

# # Q3
# words = input("Enter the Sentence:~").lower()
# letter = input("Enter the letter:~").lower()
# count = 0
# for i in words:
#     if i == letter:
#         count += 1
# print(count)

# word = input("Enter the Snntence:~").lower()
# letter = input("Enter the letter:~")
# count = 0 
# for i in word:
#     if i in letter:
#         count += 1
# print(count)

# # Q4
# words = input("Enter the String:~").lower()
# vowels = "aeiou"
# count = 0
# for i in words:
#     if i in vowels:
#         count += 1 
# print(count)

# word = input("Enter the sentence:~").lower()
# vowels = "aeiou"
# count = 0
# for i in word:
#     if i in vowels:
#         count += 1
# print(count)

# # Q5
# words = input("Enter the Sentence:~").lower()
# vowels = "aeiou"
# count = 0
# for i in words:
#     if i.isalpha() and i not in vowels:
#         count += 1 
# print(count)

# s = input("Enter the Sentence:~").lower()
# vowels = "aeiou"
# count = 0
# for i in s:
#     if i not in vowels:
#         count += 1
# print(count)

# # Q6
# words = input("Enter the string:~")
# upper = 0
# lower = 0
# for i in words:
#     if i.isupper():
#         upper+=1
#     if i.islower():
#         lower+=1
# print("Upper",upper)
# print("lower",lower)

# word = input("Enter the Sentence:~")
# upper = 0
# lower = 0
# for i in word:
#     if i.isupper():
#         upper += 1
#     elif i.islower():
#         lower += 1
# print("upper",upper)
# print("lower",lower)

# # Q7
# words = input("Enter the String:~").lower()
# vowels = "aeiou"
# vowels_count = 0
# consonents = 0 
# for i in words:
#     if i in vowels:
#         vowels_count += 1
#     elif i.isalpha():
#         consonents += 1
# print(vowels_count)
# print(consonents)

# word = input("Enter the Sentence:~").lower()
# vowels = "aeiou"
# vowels_count = 0
# consonents = 0
# for i in word:
#     if i in vowels:
#         vowels_count += 1
#     elif i not in vowels:
#         consonents += 1
# print("consonents",consonents)
# print("vowels",vowels_count)


# # Q8
# words = input("Enter the username:~")
# upper = 0
# lower = 0
# for i in words:
#     if i.isupper():
#         upper+=1
#     elif i.islower():
#         lower+=1
# print("upper",upper)
# print("lower",lower)



# # Q9
# nums = list(map(int,input("Enter the numbers:~").split()))
# total = 0
# for i in nums:
#     total+=i 
# print("Total =", total)

# nums = list(map(int,input("Enter the String:~").split()))
# total = 0
# for i in nums:
#     total += i
# print(total)

# # 10
# nums = list(map(int,input("Enter the Numbers:~").split()))
# even = 0 
# odd = 0
# for i in nums:
#     if i % 2 == 0:
#         even += 1
#     else:
#         odd += 1
# print("Even",even)
# print("Odd",odd)

# list = [0,3,8,5,10,12]
# even = 0
# odd = 0
# for i in list:
#     if i % 2 == 0:
#         even += 1
#     else:
#         odd += 1
# print(even)
# print(odd)

# # Q11
# nums = list(map(int,input("Enter the numbers:~").split()))
# target = int(input("Enter the target number:~"))
# count = 0 
# for i in nums:
#     if i == target:
#         count+=1
# print("count",count)

# # Q 12 
# nums = list(map(int,input("Enter the Numbers:~").split()))
# highest = nums[0]
# lowest = nums[0]
# for i in nums:
#     if i > highest:
#         highest=i
#     elif i < lowest:
#         lowest=i
#     difference = highest - lowest
# print("Highest",highest)
# print("lowest",lowest)
# print("Difference",difference)

# # Q 13
# nums = list(map(int,input("Enter the number:~").split()))
# highest = nums[0]
# count = 0
# for i in nums:
#     if i > highest:
#         highest = i
# for i in nums:
#     if i == highest:
#         count += 1 
# print("Most visitors =", highest)
# print("Days =", count)

# # Q 14
# ticket_price = list(map(int, input("Enter the price:~").split()))
# lowest = min(ticket_price)
# count = ticket_price.count(lowest)
# print("lowest",lowest)
# print("Ticket",count)

# # Q 15
# a = set(map(int,input("Enter the numbers:~").split()))
# result = sorted(a)
# print(result)

# Q16
# a =  set(input("citys:~").split())
# result = len(a)
# print(result)

# Q17 
seats = set(map(int,input("Enter the seat").split()))
seat = int(input())
