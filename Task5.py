product_name=[]
product_price=[]
for product in range(3): 
    product=input("tell your product name: ")
    price=input(f"tell your {product} price: ")
    product_name.append(product)
    product_price.append(price)
     
# print(product_name, product_price)  
with open("products.txt", "w") as products:
    for i in range(len(product_price)):
        products.write(product_name[i]+"      ")
        products.write(product_price[i]+" Rs\n")
    
         
        
with open("products.txt", "r") as products:
    a=products.read()
    print(a)
