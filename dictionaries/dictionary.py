# object/dictionary

students = ['billy', 'bob', 'sally']
# contact = ["34534", "6463", "4567457"]

# print(students[1])
# print(contact[1])

# Create a dictionary with curly braces
# key : value
# contact = {"billy": "34534", "bob": "6463", "sally":"4567457"}

# print(contact["billy"])

# name = input("Give me the name of who you want to call: ")
# print(contact[name])

# Creating a menu

menu = {'burger': 14.50, "salad": 27.0, "chicken tendies": 33}

# order = input("What do you want to eat? (burger|salad|chicken tendies)")
# cost = menu[order]
# print("You owe ", cost)

# Be careful of Key errors (trying to access a key that does not exist in the dictionary)

# Accessing values in dictionaries using .get (will avoid key Errors if we try to get the value to a key that doesn't exist)

# cost = menu['burger']
cost = menu.get('wings', "This item is unavailable")
print(cost)

# Membership checks in dictionaries

print("chicken breast" in menu)
print("chicken tendies" in menu)
