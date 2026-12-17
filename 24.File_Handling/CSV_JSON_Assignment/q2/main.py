import csv 
products = [["pen",10],["Notebook",50],["pencil",5]]
with open("products.csv","w",newline="") as file:
    write = csv.writer(file)
    write.writerow(["name", "price"])
    write.writerow(products)
    