decimal_number = int(input("enter a decimal number"))
binary = f""
while decimal_number // 2 != 0:

    binary =  str(decimal_number% 2)+binary
    decimal_number = decimal_number // 2
binary =  str(decimal_number% 2)+binary    
print(f"binary value is {binary}")



    
                          