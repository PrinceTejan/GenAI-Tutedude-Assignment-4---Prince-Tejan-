with open("sales_data.txt", "r") as data:
    a=data.read()
    print(a)
  
total_sales=0    
    
with open("sales_data.txt", "r") as data:
    a=data.readlines()
    for integer in a:
        intdata=int(integer)
        total_sales=total_sales+intdata
    print("total sales: ",total_sales)    
        
data_list=[]
with open("sales_data.txt", "r") as data:
    a=data.readlines()
    for d in a:
        b=int(d.strip())
        data_list.append(b)
    print("highest sales: ",max(data_list))
    print("lowest sales: ",min(data_list))
    print("average sale: ", sum(data_list)/len(data_list))    
    

    