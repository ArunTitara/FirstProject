# todo:
# Accounting program
# create a dictionary with username and password where username is key and password is value
# create a dictionary with username and bank_balance where username is key and bank_balance is value
# get user ko username and password 
# check if the username exists and the password matches . if yes print login successful else print login failed
# if login is successful, show 2 options, 1. Show user details, 2. Add Balance
# if user choice 1, show user details (username and bank balance)
# if user choice 2, get amount to add from user, add the amount to bank balance and show updated bank balance

# dictionaries
users = {"arun": 1234, "sita": 4321}
balances = {"arun": 5000, "sita": 3000}

def log_in():
    username = input("Enter username: ")
    password = int(input("Enter password: "))

    if username in users and users[username] == password:
        print("Login successful ")

        print("1. Show user details")
        print("2. Add balance")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Username:", username)
            print("Bank Balance:", balances[username])

        elif choice == 2:
            amount = int(input("Enter amount to add: "))
            balances[username] += amount
            print("Updated Bank Balance:", balances[username])

        else:
            print("Invalid choice ")

    else:
        print("Login failed ")


log_in()
