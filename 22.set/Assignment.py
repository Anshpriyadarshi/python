#Question 1
set1 = set(map(int, input("Enter set: ").split()))
print(set1)

#Question 2
a = set(map(int, input().split()))
b = int(input())
print(b in a)

#Question 3
a = set(map(int, input().split()))
b = int(input())
a.add(b)
print(a)

#Question 4
a = set(map(int, input().split()))
b = int(input())
a.remove(b)
print(a)

#Question 5
a = set(input().split())
print(len(a))

#Question 6
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a.union(b))

#Question 7
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a.intersection(b))

#Question 8
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a.difference(b))

#Question 9
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a.symmetric_difference(b))

#Question 10 
a = set(map(int, input().split()))
b = list(map(int, input().split()))
for i in b:
    a.discard(i)
print(a)

#Question 11
a = set(map(int, input().split()))
b = set(map(int, input().split()))
c = a.intersection(b)
print(len(c))

#Question 12
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a.difference(b))
print(b.difference(a))

#Question 13
a = set(input().split())
b = set(input().split())
c = a.union(b)
print(len(c))

#Question 14 
a = set(input().split())
b = set(input().split())
print(a.difference(b))

#Question 15 
a = set(map(int, input().split()))
b = set(map(int, input().split()))
c = set(map(int, input().split()))
x = a.intersection(b).difference(c)
y = b.intersection(c).difference(a)
z = a.intersection(c).difference(b)
print(x.union(y, z))