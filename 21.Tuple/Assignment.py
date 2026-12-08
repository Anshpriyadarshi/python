#Question 1
tuple1 = (4, 7, 9)
print(tuple1)

#Question 2
tuple1 = tuple(input("Enter tuple: ").split())
print(tuple1[0])
print(tuple1[-1])

#Question 3
tuple1 = tuple(input("Enter tuple: ").split())
print(len(tuple1))

#Question 4
tuple1 = tuple(input("Enter tuple: ").split())
fruit = input("Enter the fruit: ")
print(fruit in tuple1)

#Question 5
tuple1 = tuple(map(int, input("Enter tuple: ").split()))
print(tuple1[1 : 4])

#Question 6
a = (1, 3, 5)
b = (2, 4)
result = a + b
print(result)

#Question 7
a = ("ha", "ho")
n = 3
print(a * n)

#Question 8 
a = (5, 2, 5, 7, 5, 9)
target = 5
print(a.count(target))

#Question 9
a = (14, 3, 9, 6)
print(min(a))
print(max(a))
print(sum(a))

#Question 10
a = ("Mina", 21, "Pune")
name, age, city = a
print(name)
print(age)
print(city)

#Question 11
a = (3, 6, 9, 12, 15)
print(a[::-1])

#Question 12
a = (10, 20, 30, 40, 50)
first, *middle, last = a
print(first)
print(middle)
print(last)

#Question 13
a = (8, 4, 6, 4, 2)
target = 4
print(a.index(target))

#Question 14
a = (5, 10, 15, 20)
b = a + (25,)
print(b)

#Question 15
a = 7
b = 12
a, b = b, a
print(a)
print(b)

