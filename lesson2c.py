# A dictionary is a dta type that stores data in terms of key - value pair.
# It is introduced by the use of curly braces
# The values stored inside a dictionary can be of any data type.

# To access the values in a dictionary we use the keys

phonebook = {
    "Benson" : "+25471234678",
    "Mary" : "+254712346578",
    "Stephen" : "+25412345698"
}

# Showing the entire dictionary
print(phonebook)
print(type(phonebook))

# Printing out Benson's number
print(phonebook["Benson"])

print('================')

player = {
    "Name" : "Messi",
    "Age" : 40,
    "Teams" : ["PSG", "Barcelona"],
    "more" : {
        "Children" : 3,
        "Residence" : "USA",
        "Phone" : (+245712365455, +254712589451, +254712587841)
    }
}

# Print Barcelona - the second team he palyed for
print(player["Teams"][1])

# Print  Messi second number
print(player["more"]["Phone"][1])
