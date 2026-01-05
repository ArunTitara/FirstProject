
animals = ["cat","dog","apple","cow","goat"]

# todo:
# print out the data in even position
print(animals[0:5:2])

# print out the data in odd position
print(animals[1:5:2])

# print out mindrisers in reverse
a = "mindriser"
print(a[::-1])

# print out the reverses of data in animals variable
print(animals[ : :-1])

#create a list of names
names = ["arun","lakhan","parash","rakesh","amrit"]
user_name = input("enter the name of user:")
if user_name in names:
    print("The name exists.")
else:
    print("The name doesnot exists.")

#get 2 numbers from user
#check which one is greater and print it out
num_1 = input("enter the first number")
num_2 = input("enter the second number")
if(num_1>num_2):
    print(f"{num_1} is greater than {num_2}")
else:
    print(f"{num_2} is greater than {num_1}")


#Simple Calculator
#get 2 number from user
numb_1 = int(input("enter the first number:"))
numb_2 = int(input("enter the second number:"))
get_operator = input("enter +,-,*,/")
if get_operator == "+":
    print(f"The additon of two number is {numb_1} and {numb_2} is {numb_1+numb_2}")
elif get_operator == "-":
    print(f"The subtraction of two number is {numb_1} and {numb_2} is {numb_1-numb_2}")
elif get_operator == "*":
     print(f"The multiplication of two number is {numb_1} and {numb_2} is {numb_1*numb_2}")
elif get_operator == "/":    
      print(f"The division of two number is {numb_1} and {numb_2} is {numb_1/numb_2}")
    


# ask the age of the user # Nested
user_age = input("enter the age of user:")
try:
 if int(user_age) >= 18:
    ask_user = input("you have license or not(y/n)")
    if ask_user == "y":
        print("you can ride bike")
    else:
        print("you are not eligible to ride bike")
 elif int(user_age) < 18:
    user = input("you want to get license (y/n):")
    if user == "y":
        print("you must have age of 18")
    if user == "n":
        print("Ok! Thankuyou")
 else:
    print("out of the statement")
except ValueError:
    print("invalid input!age must be number.")
    
# Mark Evaluator
mark = int(input("Enter your exam mark: "))

if mark >= 90 and mark < 100:
    print("Excellent")
elif mark >= 80 and mark < 90:
    print("Very Good")
elif mark >= 70 and mark < 80:
    print("Good")
elif mark >= 60 and mark < 70:
    print("Better")
elif mark >= 50 and mark < 60:
    print("Fair")
elif mark >= 40 and mark < 50:
    print("Pass")
elif mark < 40:
    print("Fail")
