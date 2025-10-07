# for loops allows us to "do something" FOR every item in a collection

fruits = ["apple", "banana", "orange", "blueberry", "pineapple", "apple", "banana","apple"]

# fruit is a temporary variable, who value changes with every iteration

counter = 1
for fruit in fruits:
  print(f"Iteration: {counter}")
  print(fruit)
  counter += 1

# counter = 0
# while(counter < len(fruits)):
#   print(fruits[counter])
#   counter += 1

for fruit in fruits:
  if 'apple' in fruit:
    print("found a 'apple' fruit")
    print(fruit)


name = "Allan"
for letter in name:
  print(letter)


for index, fruit in enumerate(fruits):
  print(f"At index {index} the value is {fruit}")