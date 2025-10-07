# fruit1 = "Apple"
# fruit2 = "banana"
# fruit3 = "orange"

# index into a list to grab a specific item in the list
#           0         1           2         3
fruits = ["apple", "banana", "orange", "blueberry", "pineapple", "apple", "banana","apple"]

print(fruits[-1])

# adding to a list using .append
# fruits.append("strawberry")

# # removing from a list by value
# fruits.remove("orange")

# # removing from a list by index
# fruits.pop(1)

# # remove last element in a list
# fruits.pop()

# # removing based on index using del
# del fruits[0]

# # clears the list
# fruits.clear()

# print(fruits)

# membership check using 'in' keyword
# if 'apple' in fruits:
#   print("We have an apple")
#   fruits.remove("apple")
#   print("apple has been removed")

# print("apple" in fruits)


while "apple" in fruits:
  fruits.remove("apple")
  print("apple has been removed")

print("All apples have been removed")
print(fruits)