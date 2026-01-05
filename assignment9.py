# create dictionary with user datail(username, password, usertype[buyer,seller])
# create dictionary with product datail(name, description, price)
# get username and password from user
# check if username exists and password is corrent, if yes get usertype, print user login succcess.
# after login, 
# if usertype is seller, show options 1. View my Products, 2. Add Product(name, description, price)
# if usertype is buyer, show options 1. View all Products, 2. Buy Product
# if user credentials does not match, print a statement

user = [{"username":"shyam","password":"1234","usertype":"seller"},
        {"username":"ram","password":"1234","usertype":"buyer"},
        {"username":"shyam","password":"1234","usertype":"seller"},
        {"username":"shyam","password":"1234","usertype":"seller"}]

products = [{"name":"Books", "description":"Has Pages", "price": 400},
            {"name":"Food", "description":"Eat", "price": 100}]

username = input("enter the username:")
password = input("enter the password")

def login():
    for a in user:
        if a["username"] in username and a["password"] == password:
            print("login successfully.")
            usertype = a["usertype"]
            print(usertype)
            break
        else:
            print("user credentials does not match.")
            
def buyer():
    usertype = login()
    
buyer()


    
