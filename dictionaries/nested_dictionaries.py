contact = {
  "Billy": {
    "phone": "12345678",
    "email": "billy@billy,com",
    "fav_food": ["pasta", "donuts", "sushi"],
    "address": {
      "street": "1123 fun street",
      "city": "Python city",
      "zip": "12345"
    }
  },
  "Bob": {
    "phone": "7894563",
    "email": "bob@gmail.com",
    "fav_food": ["pizza", "donuts", "sandwiches"],
    "address": {
      "street": "12 street",
      "city": "Python city",
      "zip": "12345"
    }
  }
}


# names = list(contact.keys())
# print(names)

names = list(contact)
print(names[0])

print(f"{names[0]}: {contact["Billy"]["phone"]}")


for name in contact:
  print(f"{name} {contact[name]["phone"]}")


print(contact["Bob"]["address"]["city"])

print(contact["Bob"]["fav_food"][1])


def add_contact():
  # Step 1: Get user info
  name = input("Enter contact name: ")
  phone = input("Enter contact phone: ")
  email = input("Enter contact email: ")
  street = input("Enter contact street: ")
  city = input("Enter contact city: ")
  zip = input("Enter contact zip: ")

  # Step 2: Create nested dictionary
  info = {
    "phone": phone,
    "email": email,
    "address": {
      "street": street,
      "city": city,
      "zip": zip
    }
  }

  # Step 3: Create a new key value pair in contact dictionary with the name as the key and the info dictionary as the value
  contact[name] = info
  print(contact)

add_contact()

