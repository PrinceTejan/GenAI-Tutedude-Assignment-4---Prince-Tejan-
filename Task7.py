prices={
    "Mouse":500,
    "Keyboard":800,
    "Monitor":7000,
    "Pendrive":400,
    "Camera":5000
    }

disc=int(input("tell a dicount percent: "))

with open("discount_report.txt", "w") as dsreport:
    for i,j in prices.items():
        after_disc=j*(100-disc)/100
        dsreport.write(i+"      ")
        dsreport.write(str(j)+"      ")
        dsreport.write(str(after_disc)+'\n')
        
with open("discount_report.txt","r" ) as discreport:  
    a=discreport.read() 
    print(a)    