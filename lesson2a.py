# Python lists
# A list in python is a collection of items that are ordered in a certain way.
# A list is introduced by the use of the square brackets []
# The items of a list are stored inside of indexes. Note: In programming we start counting from index (0).
# A list is mutable i.e the content can be changed

cars = ["BMW", "Benz", "Hiance", "Prado", "Probox", "Mclaren", "Range"]

print(cars)
print(type(cars))

# Accesing items of a list
print(cars[2])
print("The car on index four is:", cars[4])


# List slicing - This is creating a list from a given bigger list
print(cars[4:])

# Printing from index zero to three
print(cars[:4])

# Printing from Hiance to Probox
print(cars[2:5])

# list - Mutability
# we use the function append to add an item at the end of a list

cars.append("Mercedes")
print(cars)

cars.append("Subaru")
print(cars)

# We use the popo function to remove an item at the end of the list
cars.pop()
print(cars)

# We can use an index to add items to a list
cars[5] = "Pajero"
print(cars)

# We can use the sort function

cars.sort()
print(cars)

# Reverse sort
cars.sort(reverse=True)
print(cars)

# Sort a lsit with mixed cases

# Ways of removing items on a list
cars.pop(4)
print(cars)

del cars[4]
print(cars)

cars.remove("BMW")
print(cars) 