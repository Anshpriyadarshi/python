#Question 9
with open("source.txt", "r", encoding="utf-8") as copy:
    source = copy.read()
with open("destination.txt", "w", encoding="utf-8") as paste:
    paste.write(source)