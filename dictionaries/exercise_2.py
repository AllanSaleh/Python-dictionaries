# Task 1: Build this inventory structure
inventory = {
    "electronics": {
        "laptop": {"price": 999, "stock": 5},
        "phone": {"price": 699, "stock": 12}
    },
    "books": {
        "python_guide": {"price": 49, "stock": 8}
    }
}

# Task 2: Access and print the laptop price
print("\nLaptop price:", inventory["electronics"]["laptop"]["price"] )

# Task 3: Update the phone stock to 10
inventory["electronics"]["phone"]["stock"] = 10

# Task 4: Add a new book: "web_development" with price 39 and stock 15
inventory["books"]["web_development"] = {"price": 39, "stock": 15}
print(inventory)

# Task 5: Add a new category "clothing" with item "t_shirt" (price: 25, stock: 20)
inventory["clothing"] = {"t_shirt": {"price": 25, "stock": 20}}

# Task 6: Print the entire updated inventory
print("\nFull inventory:", inventory)
# Your code here (hint: you can just print the whole dictionary)

print("\n=========================")
print("\n     Full inventory")
print("\n=========================")
for category, items in inventory.items():
    print(f"\n{category}:")
    for item_name, details in items.items():
        print(f"  {item_name}: ${details['price']} - Stock: {details['stock']}")
print("\n=========================")

# Bonus: Calculate total value of all laptop inventory (price × stock)
laptop_inv = inventory['electronics']['laptop']["price"] * inventory['electronics']['laptop']["stock"]
print(f"Value of laptop Inventory: ${laptop_inv}")

total = 0
for keys, value in inventory.items():
  for key, ele in value.items():
    print(ele, key)
    total += ele["price"] * ele["stock"]


print(total)