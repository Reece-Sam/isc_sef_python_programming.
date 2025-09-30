print ("1. ADD" )
print ("2. Subtract")
print ("3. Multiply")
print ("4. Divide ")
print ("5. Exponent")
print ("6. modulo")

option = int(input("Choose an operator :"))

if (option in [1,2,3,4,5,6]):
    a = int (input("Enter first number: \n"))
    b = int (input ("Enter second number: \n"))

    if (option == 1 ):
        result = a + b

    elif (option == 2):
        result = a - b

    elif (option == 3):
        result = a * b

    elif (option == 4):
        result = a // b
    
    elif (option == 5):
        result = a ** b

    elif (option == 6):
        result = a % b 

    else:
        print ("Invalid option" )

    print ("The result is:", result )
 
