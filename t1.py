name=input("Enter the user name: ")
dg=input("Enter the daily goal:")
with open("journal.txt","a") as file:
    file.write(f"{name} has a daily goal of {dg}\n")
