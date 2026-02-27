#  2. Function with parameter
# Create a function that: accept two number as parameter, return their sum, difference, product, and division

def calculate(num1, num2):
    sum = num1 + num2
    difference = num1 - num2
    product = num1 * num2
    division = num1 / num2
    print(("Sum = ", sum), ("Diffrence = ", difference), ("Product = ", product), ("Division = ", division))
   
    
calculate(100, 20)
print('========')