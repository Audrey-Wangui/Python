# Functions with parameters
# Parameters are values that get passed as arguments given to a fuction inside of the parenthesis

def greeting(name): #name is the parameter
    print(f"{name} How are you? Hope everything is fine")

greeting("Audrey")

# enables creation of reusable pieces of code

print("=======")
def message(names):
    print(f"Hello {names}. We shall be having a general meeting next week. Please avail yourself.")

message("Wangui")
print("=======")

def messages():
    print(f"Hello. We shall be having a general meeting next week. Please avail yourself.")
for x in range(5):
    messages()
print("=======")

#Create a function that accepts parameters to add two numbers
def addition(num1, num2):
    sum = num1 + num2
    print(" sum of the number is: ", sum)

addition(100, 10)