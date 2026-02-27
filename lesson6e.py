# On the try and except error block: You run codes/statements and if it is successful the try blkock will be executed otherwise the except will be executed when there is an anticipated error.


try:
    number = 100
    answer = number / 0
    print("the answre is: ",answer)
except Exception as e:
    print("there is an error: ",e)

try:
    age = int(input("Enter your age: "))
    print("Next year you will be: ", age + 1)
except Exception as e:
    print("There is an error: ", e)
