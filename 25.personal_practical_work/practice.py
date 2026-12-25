# # Even or odd 
# num = int(input("Enter the number:-"))
# if num % 2 == 0:
#     print("Even =", num )
# else:
#     print("odd =", num)

# # Sum 1 to n 
# num = int(input("Enter the number:~"))
# total = 0 
# count = 0
# for i in range(num):
#     count +=1
#     total += count
# print(total)

# # count vowels 
# word = input("Enter the word:~").lower()
# count = 0
# for ch in word:
#     if ch in "aeiou":
#         count += 1
# print(count)

# # largest of three 
# a = int(input("Enter the first number:~"))
# b = int(input("Enter the second number:~"))
# c = int(input("Enter the third Number:~"))
# if a & b < c:
#     print(c)
# elif b & c < a:
#     print(a)
# elif c & a < b:
#     print(b)
# else:
#     print("Equal")

# #Reverse a string without using loop
# word = input("Enter the word:~")
# print(word[::-1])

# ==========================================/////////////////////////////===============================================

# # Q1 = Problem Statement: Accept an integer and report whether it is positive, negative or zero. If it is not zero,
# #      also report whether it is even or odd. Finally, state whether it is divisible by both 5 and 7.


# n = int(input("Enter the number:~"))

# if n > 0:
#     print("Positive number")
# elif n < 0:
#     print("negative number")
# else:
#     print("Zero")


# if n % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")


# if n % 5 == 0 and n % 7 == 0:
#     print(n,"~ is Divisible by 5 and 7")

# # Q2 Problem Statement: Accept a sentence and create a dictionary containing each word and its frequency.
# #    Ignore uppercase/lowercase differences.

# words = input("Enter the sentence:~")
# frequency = {}
# for word in words.lower().split():
#     if word in frequency:
#         frequency[word]+=1
#     else:
#         frequency[word]=1
# print(frequency)

# # Q3 Problem Statement: Accept n integers into a list. Display the largest value, smallest value, sum and average
# #    without using a sorting function.

# num = int(input("How many numbers ? = "))
# numbers = []
# for i in range(num):
#     n = int(input("Enter the numbers:~ "))
#     numbers.append(n)
# if numbers:
#     largest = max(numbers)
#     smallest = min(numbers)
#     addition = sum(numbers)
#     average = sum(numbers) / len(numbers)
#     print(largest)
#     print(smallest)
#     print(addition)
#     print(average)

# # Q4 Problem Statement: Accept marks in three Subject.Calculate total and prercentage , then display pass/fail
# # and grade. passing requires at least 35 marks  in every subject.

# sub1 = int(input("Enter the number1:"))
# sub2 = int(input("Enter the number2:"))
# sub3 = int(input("Enter the number3:"))
# total = sub1 + sub2 + sub3
# percentage = (total / 300) * 100

# print(total)
# print(percentage)

# if sub1 >= 35 and sub2 >= 35 and sub3 >= 35:
#     print("Result: pass")

#     if percentage >= 90:
#         print("A+")
#     elif percentage >= 80:
#         print("A")
#     elif percentage >= 70:
#         print("B+")
#     elif percentage >= 60:
#         print("B")
#     elif percentage >= 50:
#         print("C+")
#     elif percentage >= 40:
#         print("c")
#     elif percentage >= 35:
#         print("D+")
#     else:
#         print("D")
# else:
#     print("fail")
#     print("F")







