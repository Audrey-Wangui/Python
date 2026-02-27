# Tuple
# A tuple is an imutable type of a lis(It cannot change)
# To intoduce a tuple, we use the parenthesis ()

counties = ("Nairobi", "Mombasa", "Nakuru", "Eldoret", "Kajiado", "Kisii")
print(counties)
print(type(counties))

# Slicing of tuples
print(counties[3:])

# Accesing items of a tuple by use of the indexes
print(counties[5])

# Note: Below will generate an error
# Attribute eror
counties.append("Machakos")
print(counties)