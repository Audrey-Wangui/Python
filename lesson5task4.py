# loop with arithmetic
# Write a function that: accepts a number n, uses for loop, calculates the sum of numbers from 1 to n

n = 30
number = 0
for sum in range(0, n + 1):
    number += sum
    print("Sum = ", number)