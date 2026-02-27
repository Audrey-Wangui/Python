gross_income = float(input("Enter Gross Income: "))
if gross_income <5999:
    print("Monthly contribution: 150")
elif gross_income >=6000 and gross_income <7999:
    print("Monthly contribution:300")
elif gross_income >=8000 and gross_income <11999:
    print("Monthly contribution:400 ")
elif gross_income >=12000 and gross_income <14999:
    print("Monthly contribution:500")
elif gross_income >=15000 and gross_income <19999:
    print("Monthly contribution:600")
elif gross_income >=20000 and gross_income <24999:
    print("Monthly contribution:750")
elif gross_income >=25000 and gross_income <29999:
    print("Monthly contribution:850")
elif gross_income >=30000 and gross_income <49999:
    print("Monthly contribution: 1000")
elif gross_income >=50000 and gross_income <99999:
    print("Monthly contribution:1500")
else:
    print("Monthly contribution:2000")