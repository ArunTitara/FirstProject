# Ecom CLI

# create dictionary with user datail(username, password, usertype[buyer,seller])
# create dictionary with product datail(name, description, price)
# get username and password from user
# check if username exists and password is corrent, if yes get usertype, print user login succcess.
# after login, 
# if usertype is seller, show options 1. View my Products, 2. Add Product(name, description, price)
# if usertype is buyer, show options 1. View all Products, 2. Buy Product
# if user credentials does not match, print a statement.





# Ecom CLI

# Sample users and products stored in memory


users = [
    {"username":"seller1","password": "pass", "type": "seller"},
     {"username":"buyer1","password": "pass", "type": "buyer"}
]

products = [
    {"name": "Notebook", "description": "200 pages", "price": 99.0, "seller": "seller1"},
    {"name": "Pencil", "description": "HB", "price": 5.0, "seller": "seller1"},

]

def login():
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    for user in users:
        if user["username"] == username and user["password"] == password:
            print(f"Login successful!")
            print(f"username: {user['username']}")
            print(f"type: {user['type']}")
            return user["username"], user["type"]

    print("Invalid username or password")
    return None


def show_products(filter_seller=None):
    print("\nProducts:")
    for idx, p in enumerate(products):

            print(f" {p['name']} - Rs.{p['price']} - {p['description']} (Seller: {p['seller']})")
       
    return None


def add_product(current_user):
    print("\nAdd Product")
    name = input("Name: ").strip()
    desc = input("Description: ").strip()

    price = float(input("Price: ").strip())
    products.append({"name": name, "description": desc, "price": price, "seller": current_user})
    print(f"Product '{name}' added successfully.")
    return


def buy_product():
    displayed = show_products()

    choice = int(input("Enter product number to buy: ").strip())

    item = products[choice]
    print(f"You bought '{item['name']}' for Rs.{item['price']}. Thank you!")

def seller_menu(username):
    while True:
        print("\nSeller Menu:")
        print("1. View my Products")
        print("2. Add Product")
        print("3. Logout")
        choice = input("Choose: ").strip()
        if choice == "1":
            show_products(filter_seller=username)
        elif choice == "2":
            add_product(username)
        elif choice == "3":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

def buyer_menu():
    while True:
        print("\nBuyer Menu:")
        print("1. View all Products")
        print("2. Buy Product")
        print("3. Logout")
        choice = input("Choose: ").strip()
        if choice == "1":
            show_products()
        elif choice == "2":
            buy_product()
        elif choice == "3":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

def main():
    username, user_type = login()

    if user_type == "seller":
        seller_menu(username)
    elif user_type == "buyer":
        buyer_menu()
    else:
        print("Unknown user type.")

if __name__ == "__main__":
    main()
