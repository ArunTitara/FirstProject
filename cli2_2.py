# show 2 options to user 1. Register 2. Login
# if choice is 1: get username, password and usertype from user and
# store it in a file
# if choice is 2: get username, password from user and
# check if it in a file and get the usertype, print login successful
# after login, 
# if usertype is seller, show options 1. View my Products read the products from
# the file, 2. Add Product(name, description, price) store it in a file
# if usertype is buyer, show options 1. View all Products from the file,
# 2. Buy Product 
# if user credentials does not match, print a statement

import json as js
print('"1.Register"')
print('"2.login"')
choice = int(input("enter (1 or 2) from user:"))
if choice == 1:
    username = input("enter the user name:")
    password = input("enter the password:")
    usertype = input("enter the usertype:")
    
    data = {
        "username":username,
        "password":password,
        "usertype":usertype
    }
    with open("random.txt","w") as file:
        js.dump(data,file,indent=4)
        
    print("username and password saved successfully.")
   
elif choice == 2:
    with open("random.txt","r") as file:
       user = js.load(file)    
    username = input("enter the user name:")
    password = input("enter the password:")
    usertype = user["usertype"]
    print(usertype)
    if user["username"] == username and user["password"] == password:
        print("login successfully.")
    if usertype == "seller":
        print('"1.View my products"')
        print('"2.add product"')
        userchoice = int(input("enter (1 or 2):"))
        if userchoice == 1:
            products = [
                {"seller":"john","product":"laptop","price":20000},
                {"seller":"motu","product":"mobile","price":10000},
                {"seller":"patlu","product":"ipad","price":40000}
            ]
        
            with open("random.txt","w") as file:
               user = js.dump(products,file,indent=4)
            
            
        if userchoice == 2:
            name = input("enter the name of products:")
            description = input("enter the description:")
            price = input("enter the price:")
            addproducts = {
                "name":name,
                "description":description,
                "price":price
            }
            with open ("random.txt","w") as file:
                js.dump(addproducts,file,indent=4)
                
    
    elif usertype == "buyer":
        print('"1.view all products from the file"')
        print('"2.Buy Product"')
        userchoice = int(input("enter (1 or 2):"))
        if userchoice == 1:
            pass
        if userchoice == 2:
            pass
    
    else:
        print("enter the buyer or seller.")
else:
    print("choose 1 or 2.Thank you!")