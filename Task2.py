file_list=[]
with open("sales_data.txt","r") as data:
    content = data.read()
    print(content)
    
with open("sales_data.txt","r") as data:    
    content_line = data.readline()
    print(content_line)
    
with open("sales_data.txt","r") as data:    
    a=data.readlines()
    for line in a:
        b=int(line.strip())
        file_list.append(b)
    
    
print(file_list)    
        
    