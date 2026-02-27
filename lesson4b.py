# Loops - > sometimes, we may need to do a piece of work a number of times repeatedly. In such cases we may use loops
# A loop is a control structure that allows us to execute a block of code repeatedly until a certain condition is met
# There are 2 types of loops in python i. The for loop and while loop

# Below is the syntax of a for loop in pythin
"""
for variable in range(n):
    #block of code to be executed
"""

for greeting in range(5):
    print("Hello Moses", greeting)

print('================')

for number in range(10, 20):
    print(number)

print('================')

# Find even numbers in the range of 50 to 71
for number in range(50, 71, 2):
    print (number)

print('================')

# Create a python program that prints the odd numbers from 100 to 150
for number in range(101, 150, 2):
   print(number)

print('================')

# Create a program that prints the multiples of three starting from 201 to 150
for number in range(201, 149, -1):
    if number %3 == 0:
        print(number)


print('================')

# Create a python program that prints the leap years in between 2000 and 2024
for year in range(2000, 2025, 4):
    print(year)

    