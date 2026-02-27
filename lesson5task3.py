# 3. Control Statements (if...elif...else)
# Write a function that: Accepts a number (use input fuction), check whether the number is: positive, negative, zero

def Verify_number():

    number=int(input("Enter number: "))
    if number>0:
     print("positive")
    elif number <=-1:
     print("negative")
    else:
     print("zero")
    
Verify_number()
    
