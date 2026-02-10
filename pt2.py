st_name1,st_name2,st_name3=input("Enter 3 student names:  \n").split()
st_marks1,st_marks2,st_marks3=input("Enter 3 student marks: \n").split()
with open("marks.txt","a") as file:
    file.write(f"{st_name1} - {st_marks1}\n") 
    file.write(f"{st_name2} - {st_marks2}\n") 
    file.write(f"{st_name3} - {st_marks3}\n") 
