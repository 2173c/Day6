'''
file =open("example1.txt","a")
file.write("\n jp nagar bangalore")
file.write("\n jp nagar bangalore")
file.close()

with open("image.jpg","rb+") as f:
   image=f.read()
   print(image)
   '''
try:
    file=open("example2.txt","r")
    print(file.read())
except FileNotFoundError:
    print("file not found")
     
finally:    print("file handling is done")