import csv

with open("students.csv", mode="r", newline="") as file:
    reader = csv.DictReader(file)   
    
    print("students who Passed:")
    for row in reader:
        if row["Status"] == "Pass":
            print(row["Name"])
