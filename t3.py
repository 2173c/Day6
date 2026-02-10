file_name = input("Enter the file name: ")
try:
    with open(file_name, "r") as file:
        print(file.read())
except FileNotFoundError :
    print("Oops! That file doesn't exist yet")
        
