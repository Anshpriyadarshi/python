"""1.Create a tuple containing the numbers 4, 7, and 9, then print the tuple."""

tuple1 = (4, 7, 9)
print(tuple1)

"""2.Given a tuple of four colors, print its first and last elements."""

tuple1 = tuple(input("Enter tuple: ").split())
print(tuple1[0])
print(tuple1[-1])

"""3.Given a tuple of numbers, print the number of elements in it."""

tuple1 = tuple(input("Enter tuple: ").split())
print(len(tuple1))

"""4.Given a tuple of fruits and a fruit name, print True if the fruit is in the tuple; otherwise print False."""

tuple1 = tuple(input("Enter tuple: ").split())
fruit = input("Enter the fruit: ")
print(fruit in tuple1)

"""5.Given a tuple of six numbers, print the elements from index 1 up to, but not including, index 4."""

tuple1 = tuple(map(int, input("Enter tuple: ").split()))
print(tuple1[1 : 4])