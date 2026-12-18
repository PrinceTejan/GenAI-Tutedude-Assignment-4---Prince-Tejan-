sales = [1200,450,980,1500,3000]
file = open("sales_data.txt","w")
for s in sales:
    
    file.write(str(s)+"\n")
file.close()    
    

file=open("sales_data.txt","r")
content=file.read()
file.close()
print(content)