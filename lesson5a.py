# python functions
# They are a block of code/statements that perform a given task/action. They can be reused throught out the program to perfrom diffrent tasks.
# Functions are defined using the def keyword. (def)
# We have 2 main types of functions i.e:
# 1. In-built functions -> They come pre-installed with the interprer i.e print(), pop(), range(), append() etc...
# 2. User defined functions -> They are created by a programmerto solve a given task.
# To define a function you need to give it a name followed by parenthesis.
# For the function body it is ususlly indented and to invoke a function we use the function name.

def greetings():
    print("Hello, how are you?")

# Below we call the function by use of its name.    
greetings()

print('=========')

# Addition function.
def addition():
    num1 = 40
    num2= 50
    sum = num1 + num2
    print("The sum of the numbers is: ", sum)

addition()
print('=========')

#Create a function that is able to multiple 3 values
def multiplication():
    num1 = 40
    num2 = 50
    num3 = 60
    product = num1 * num2 * num3
    print("Product = ", product)

multiplication()
print('=========')

# Below is a division function
def divide():
    number1 = int(input("Enter the first number"))
    number2 = int(input("Enter the second number"))
    quotient = number1 / number2
    print("The answer is: ", quotient)
    print("-------")

divide()

for function in range(5):
    divide()
# Advance so that it can read out: divide the first number... etc.


