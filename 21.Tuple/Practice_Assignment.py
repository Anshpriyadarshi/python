
#Question 1
tuple1 = (1, 2, 3, 4, 5)
print(tuple1)

#Question 2
profile = ("Mohit", 17, "Jaipur")
for i in range(len(profile)):
    print(profile[i])

#Question 3
fruits = ('apple', 'banana', 'watermelon', 'mango', 'cucumber', 'grapes')
print(fruits[0])
print(fruits[2])
print(fruits[-1])

#Question 4
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(numbers[2 : 7])

#Question 5
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(numbers[::-1])

#Question 6
a = eval(input())
b = eval(input())
print(a + b)

#Question 7
a = eval(input())
print(a * 3)

#Question 8
a = eval(input())
print(50 in a)

#Question 9
a = eval(input())
print(a.count(10))

#Question 10
a = eval(input())
print(min(a))
print(max(a))
print(sum(a))

#Question 11
a = eval(input())
for i in a:
    print(i)

#Question 12
a = int(input())
b = (a,)
print(b)
print(type(b))

#Question 13
a = eval(input())
a[0] = 50
print(a)

#Question 14
a = eval(input())
name, age, marks = a
print(name)
print(age)
print(marks)

#Question 15
a = int(input())
b = int(input())
a, b = b, a
print(a)
print(b)