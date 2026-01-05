# a simple calculator using while loop and exception handling
try:
    while True:
       print("1.add")
       print("2.subtract")
       print("3.multiplication")
       print("4.division")
       print("5.exit")
    
       choose = int(input("enter the number from (1 to 5)"))
       if choose == 5:
        print("exit")
        break
    
    
       num_1 = int(input("enter the first number:"))
       num_2 = int(input("enter the second number:"))
    
       if choose == 1:
         print(f"The additon of {num_1} and {num_2} is {num_1+num_2}")
       elif choose == 2:
         print(f"The subtraction of {num_1} and {num_2} is {num_1-num_2}")
       elif choose == 3:
         print(f"The multiplication of {num_1} and {num_2} is {num_1*num_2}")
       elif choose == 4:
         print(f"The division of {num_1} and {num_2} is {num_1/num_2}")
       else:
         print("you have entered wrong number")
except ValueError:
    print("you must have to enter number.")
    
# implement while loop and exception handling in Mark Evaluator (day 4)
# Mark Evaluator
# ask user for their exam mark
# if the mark of user is greater or equal than 90 and less than 100, print "Excellent"
# if the mark of user is greater or equal than 80 and less than 90, print "Very Good"
# if the mark of user is greater or equal than 70 and less than 80, print "Good"
# if the mark of user is greater or equal than 60 and less than 70, print "Better"
# if the mark of user is greater or equal than 50 and less than 60, print "Fair"
# if the mark of user is greater or equal than 40 and less than 50, print "Pass"
# if the mark of user is less than 40, print "Fail"
try:
 while True:
     print("1.enter the mark")
     print("2.exit")
     
     choose_num = int(input("enter the number (1 or 2):"))
     if choose_num == 2:
         print("exit")
         break
     if choose_num == 1:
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
except ValueError:
    print("enter marks in number")
    
    
#implement while loop and exception handling in Even Odd
try:
    while True:
     num = int(input("enter the number from user:"))
     if num == 0:
         print("exit")
         break
     if num % 2 == 0:
         print(f"The entered number {num} is even.")
     else:
        print(f"The entered number {num} is odd.")
except:
    print("invalid input")
    
    
# implement while loop and exception handling in weight conversion program
try:
    while True:
        number = int(input("enter the number from the user:"))
        if number == 0:
            print("exit")
            break
        Earth_weight = float(input("enter the weight:"))
        planet_number = int(input("enter the planet number:"))
        if planet_number == 1:
           print(f"The weight of user in Mercury is {Earth_weight*0.38:.2f}")
        elif planet_number == 2:
          print(f"The weight of user in Venus is {Earth_weight*0.91:.2f}")
        elif planet_number == 3:
          print(f"The weight of user in Mars is {Earth_weight*0.38:.2f}")
        elif planet_number == 4:
         print(f"The weight of user in Jupiter is {Earth_weight*2.53:.2f}")
        elif planet_number == 5:
         print(f"The weight of user in Saturn is {Earth_weight*1.07:.2f}")
        elif planet_number == 6:
         print(f"The weight of user in Uranus is {Earth_weight*0.89:.2f}")
        elif planet_number == 7:
         print(f"The weight of user in Neptune is {Earth_weight*1.14:.2f}")
        else:
         print("Invalid planet number")
except ValueError:
    print("weight must be in number.")

# todo:
# create a list of hobbies
# create sentance using each of the hobbies listed in the list using for loop
hobbies = ["playing ml","badminton","sleeping","cycling"]
for a in hobbies:
    print(f"I enjoy {a} in free timee.")
    
# create a list of numbers
# print out the even numbers from the list using for loop
list = [1,2,3,4,5,6,7,8,9,10]
for even in list:
    if even % 2 == 0 :
        print(even)
    
# create a list of username
# create a list with password  arrange the username and password in order
# ask user for their username and password
# check if the username and password exist in the list and if they are correct
username = ["lakhan","amrit","rakesh","parash"]
password = ["hehe1","hehe2","hehe3","hehe4"]
ask_username = input("enter the username:")
ask_password = input("enter the password")
for name in range(len((username))):
    if ask_username == username[name] and ask_password == password[name]:
        print("login successfully")
        break
    elif ask_username != username[name] and ask_password != password[name]:
        print("login unsuccessfully")
        break
        