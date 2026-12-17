import csv
with open("employees.csv","a",newline="") as file:
    writer = csv.writer(file)
    writer.writerow([103,"Amit"])


