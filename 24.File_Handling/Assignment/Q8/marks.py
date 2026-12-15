#Question 8
total = 0
count = 0
with open("marks.txt", "r", encoding="utf-8") as marks:
    for line in marks:
        marks_lines = int(line.strip())
        total += marks_lines
        count += 1
if count > 0:
    average = total / count
else:
    0
print(f"Total: {total}")
print(f"Average: {average}")