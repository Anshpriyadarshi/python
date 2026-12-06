
"""1.Create a tuple containing five numbers and print it."""

tuple1 = (1, 2, 3, 4, 5)
print(tuple1)

"""2.Create a tuple containing your name, age, and city. Print each value using indexing."""

profile = ("Mohit", 17, "Jaipur")
for i in range(len(profile)):
    print(profile[i])

"""3.Create a tuple of six fruits. Print the first, third, and last elements."""

fruits = ('apple', 'banana', 'watermelon', 'mango', 'cucumber', 'grapes')
print(fruits[0])
print(fruits[2])
print(fruits[-1])

"""4.Create a tuple of numbers from 1 to 10. Print the elements from index 2 to index 6 using slicing."""

numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(numbers[2 : 7])

"""5.Reverse a tuple using slicing."""

numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(numbers[::-1])
