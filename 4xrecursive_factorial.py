def fact(n):
    if n == 0:
        return 1
    
    elif n <=0:
     print ("Invalid input: must be >= 0")

    else: 
        return n*fact(n-1)
    
n = int(input("Enter the number :"))
fact(n)

result = fact (n)
print (result)