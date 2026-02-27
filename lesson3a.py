# Boolean - This is a data type that evaluates to true or false

isRaining = False
print(isRaining)
print(type(isRaining))

paidloan = True

# Comparison operators: They are used to compair two or more statements and they usually return a boolean answer

number1 = 2
number2 = 5

print("Is number 1 greater than number two?", number1 > number2)
print("Is number 1 less than number two?", number1 < number2)
print("Is number 1 greater than  or equal to number two?", number1 >= number2)
print("Is number 1 less than or equal to number two?", number1 <= number2)
print("Is number equal to number two?", number1 == number2)
print("Is number 1 not equal to number two?", number1 != number2)

# Logical operators
# Logical AND
# It returns true if and only if the condition/statement evaluates to true
print((3>1) and (7>6))

# Logical or
# It evaluates to true if one of the conditions/statements is true
print((3>1) or (7<6))

# Logical not
# It is used to negate a condition/statement
print(not(90 >70))