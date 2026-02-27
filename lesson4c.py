# A for loop can alson be used to iterate through a list, tuple, string or dictonary

name = "Audrey"

for letter in name:
    if letter == ("r"):
        print("This is letter r")
    else:
        print(letter)

print('================')

# Below is a list of counties
counties = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret", "Kajiado", "Machakos", "Meru", "Embu" ]
print(counties)

for county in counties:
    print(county)

print('================')

print(input("Enter county: "))
found = False
for county in counties:
    if "Narok" in counties:
        found = True
        break
if found:
        print("the county is part of the list")
else:
        print("the county is not part of the list")
        
print('================')   

# the for loop can also be used to iterate throught a dictionary


player = {
    "Name" : "Mbape",
    "age" : "25",
    "teams" : ["PSG", "Manco","France"],
    "nationality": "French"   
}
for key in player:
    print(key)

print('================')

for value in player:
    print(player[value])

print('================')

 # Loop through the teams the player has played for

for teams in player["teams"]:
    print(teams)