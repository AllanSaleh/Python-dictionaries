menu = {'burger': 14.50, "salad": 27.0, "chicken tendies": 33}

# Adding to a dictionary
# syntax dictionary[new_key] = new_value
menu["fries"] = 2.50


# modifying a dictionary
# syntax dictionary[existing_key] = new_value
menu['salad'] = 20.50



# Checking if a key exists before trying to add it
if 'salad' in menu:
  print("salad already on the menu")
else:
  menu['salad'] = 50.00

  
def add_item():
  item = input("Enter an item to add: ")
  if item in menu:
    print(f"{item} already on the menu")
  else:
    price = float(input("Enter a price: "))
    menu[item] = price
    print(f"Successfully added {item}: {price}")
    print(menu)

add_item()
