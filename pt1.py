name0=input ("Enter first friend name: \n")
name1=input ("Enter second friend name: \n")
name2=input ("Enter third friend name: \n")
with open("friends.txt","a") as file:
  mark0=input("Enter first friend marks: \n")
  mark1=input("Enter second friend marks: \n")
  mark2=input("Enter third friend marks: \n")
with open("friends.txt","a") as file:
    file.write(f"{name0}{mark0}\n")
    file.write(f"{name1}{mark1}\n")
    file.write(f"{name2}{mark2}\n")