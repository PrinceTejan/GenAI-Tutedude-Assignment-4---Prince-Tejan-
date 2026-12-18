with open("sales_data.txt","a") as adding_data:
    adding_data.write('5000'+"\n")
    adding_data.write('2500'+"\n")
    adding_data.write('1700'+"\n")
    
    
with open("sales_data.txt","r") as showing:
    a=showing.read()
    print(a) 