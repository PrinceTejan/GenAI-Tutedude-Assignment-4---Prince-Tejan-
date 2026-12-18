import os

asking=input("enter a file name: ")
file= os.path.exists(asking)

if file:
    with open(asking, "r") as newf:
        b=newf.read()
        print(b)
else:
    print("File not found. Please check the filename.")
            