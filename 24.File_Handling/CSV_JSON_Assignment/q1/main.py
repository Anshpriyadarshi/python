import csv
with open("Student.csv","r",) as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        name = row[0].strip()
        marks = row[1].strip()
        print(f"{name}:{marks}")
