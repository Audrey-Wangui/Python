# 1. Function without parameters
# Create a function that: takes no parameters, use arithmetic operators to calculate the are of a rectangle, print results

def area_of_rectangle():
    length = int(input("Enter length: "))
    width =int(input("Enter width: "))
    area = length * width
    print("Area = ", area)
area_of_rectangle()
print('========')