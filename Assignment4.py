# 1. Create a Program to find Simple Interest.
p = 50000
r = 5
t = 2
interest = (p * r * t)/100
print("simple interest is: ", interest)

print('========')

# 2. Create a program to find Body Mass Index.
weight = 60
height = 158
BMI = weight / (height**2)
print("BMI: ", BMI)

print('========')

# 3. Create a program to find area of a triangle.
side_1 = 50
side_2 = 60
side_3 = 70
Area_triangle = side_1 * side_2 * side_3
print("Area of the triangle is: ", Area_triangle)

print('========')

# 4. Create a program to find area of a circle.
radius = 14
import math
Area_cirlce = math.pi * radius**2
print("Area of the circle is: ", Area_cirlce)

print('========')

# 5. print the dictionary.
#Find the sum of all items in above dictionary.

shopping = {
    'sugar': 120,
    'rice': 200,
    'milk': 60,
    'bread':60
}
print(shopping)
total = sum(shopping.values())
print(total)

print('========')

# 6. What happens when we try to retrive a value using the expression print(person['susan])
person = {'John': 40, 'Peter': 45}
try:
    print(person["susan"])
except KeyError :
    print("Key non-existant")

# Answer = C
print("=========")

# 7. Create a list of town and reverse it
towns = ("Nairobi", "Mombasa", "Kisumu", "Eldoret", "Nakuru")
reversed_towns = towns[: :-1]
print(reversed_towns)

# 8. Create a Loop to print from 10 to 40

for numbers in range(10, 41):
    print(numbers)

print("========")

# 9. Create a loop to print from -10 to -50
negative = -9
while negative >= -49:
    negative = negative - 1
    print(negative)

print("=======")
# 10. Create a Function to check if year is leap or not
year = int(input("Enter year: "))
if year % 4 == 0:
    print("This is a leap year")
else:
    print("This is not a leap year")

print("=======")

# 11. Create a function to find Body Mass Index
weight = int(input("Enter weight: "))
height = int(input("Enter height: "))
BMI = weight / (height ** 2)
print("The BMI is: ", BMI)

print("========")

# 12. Using if statements, write a python program to check how much a traveller would pay based of distance
distance = int(input("Enter distance: "))
if distance <= 100:
    print("cost = 5.00")
elif distance > 100 and distance <= 500:
    print("cost = 8.00")
elif distance > 500 and distance <= 1000:
    print("cost = 10.00")
else:
    print("cost = 12.00")

print ("=======")

# Create a python program to find if number is odd or even
number1 = int(input("Enter number: "))
if number1 % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")