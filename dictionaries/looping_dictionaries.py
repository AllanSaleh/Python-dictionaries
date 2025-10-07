menu = {'burger': 14.50, "salad": 27.0, "chicken tendies": 33}

# basic looping (default loops over the keys of the dictionary)
for item in menu:
  print(item)

print(menu.items())

print("PRINTING KEY AND VALUES")
for food, price in menu.items():
  print(f"{food}: {price}")


print("PRINTING VALUES")
print(menu.values())
for price in menu.values():
  print(price)