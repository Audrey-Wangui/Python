# Create a python program that is able to determine wheteher is an even number or odd
# number = int (input("Enter number"))
# if number%2 == 0:
#     print("Number is even")
# else: print("Number is odd")

# Create a python program that is able to determine whether a person can donate blood based on the age and weight of a person.
# If the weight is greater than 50kgs and age is above eighteen, person can donate, else not possible.

print('=====')

weight = float(input("Enter person's weight: "))
age = int(input("Enter person's age: "))

if age >18 and weight >50:
     print("valid donor")
else: 
    print("invalid donor")
