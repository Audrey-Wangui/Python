# Test 1
# By use of a function that accepts parameters,calculate the simple interest given principle as 45000, rate is 7% and time taken is 8 years. (si = p*r*t/100)
# Use the same function inside of a loop to calculate two other simple interests. note use your own principle, rate and time
 
def simple_interest(p, r, t):
    interest = (p * r* t)/100
    print("simple interest is: ", interest)

simple_interest(45000, 7, 8)
simple_interest(12000, 10, 5)