#making a simple calculator using function
def calculator(num1,num2):
    print("1.addition")
    print("2.subtraction")
    print("3.multiplication")
    print("4.division")
    print("5.exit")
    
    try:
        while True:
            choose_number = int(input("enter the number from (1 to 5) "))
            if choose_number == 5:
                print("exit")
                break
            if choose_number == 1:
                print(f"The additon of {num1} and {num2} is {num1+num2}")
            elif choose_number == 2:
                print(f"The subtraction of {num1} and {num2} is {num1-num2}")
            elif choose_number == 3:
                print(f"The multiplication of {num1} and {num2} is {num1*num2}")
            elif choose_number == 4:
                print(f"The division of {num1} and {num2} is {num1/num2}")
            else:
                print("exit")
    except ValueError:
        print("enter number only.")
    except ZeroDivisionError:
        print("dont divide by 0.")
calculator(5,0)
    

#weight conversion program with functions
# # 4. The year is 2199... we have become an interplanetary species and can travel to other planets in the solar system! 🚀
# # Create a weight conversion program that:
# # Asks the user what their Earth weight is (as a float).
# # Asks the user for a planet number (as an int).
# # Then, use an if/elif/else statement to calculate the user's weight on the destination planet.
# # To calculate the user's weight:
# # destination weight=Earth weight × relative gravity
# # Number	Planet	Relative Gravity
# # 1	Mercury	0.38
# # 2	Venus	0.91
# # 3	Mars	0.38
# # 4	Jupiter	2.53
# # 5	Saturn	1.07
# # 6	Uranus	0.89
# # 7	Neptune	1.1
# # If the user enters a planet number outside of 1 - 7, print a message that says 'Invalid planet number'.
def weight_conversion():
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
weight_conversion()


#1. Write a program that converts a temperature from Celsius to Fahrenheit. Formula: F = (C × 9/5) + 32.
def conversion():
    C = float(input("enter the temperature in celsius"))
    F = (C * 9/5) + 32
    print(F)
conversion()


#2.Write a program that asks for the user's age as input (string), converts it to an integer, and calculates what their age will be in 10 years
user_age = input("enter the age:")
a = int(user_age)
print(a+10)

#3.Write a program that takes a decimal number as input and prints both the integer part and the decimal part separately.
qns = float(input("enter the decimal number:"))
integer_part = int(qns)
print(integer_part)
decimal_part = qns - integer_part
print(decimal_part)

#4.Create a program that calculates the average of five numbers entered by the user.
total = 0
for i in range(5):
    user = float(input("enter the number"))
    total = total + user
average = total/5
print(average)
    
    
#5.Build a simple tip calculator: ask for the bill amount and tip percentage, then calculate the tip and total.

bill_amount = float(input("enter the bill amount"))
tip_per = float(input("enter the tip percentage"))
tip = 0
tip = (tip_per * bill_amount)/100
print(f"the tip amount is {tip}")
total = bill_amount + tip
print(f"the total amount is {total}")

#6.Use //= to repeatedly divide a number by 2 until it becomes 1. How many divisions did it take? Print it out
num = i#nt(input("enter the number:"))
divisions = 0
while num > 1:
    num = num // 2
    divisions = divisions + 1
print(divisions)

#7.Create a program that checks if a number is between 1 and 100
num = int(input("enter the number:"))
if 1 < num < 100:
    print("the number is betwenn 1 and 100")
else:
    print("The number is not between 1 and 100")
    
#8.Write a program that checks if a user's input contains the word "Python".
user_input = input("enter the word:")
if user_input == "python":
    print("user's input contains the word 'python'")
else:
    print("user's input does not contains the word 'python'")
    
#9.Ask for a sentence and check if it contains any vowels (a, e, i, o, u).
sentence = input("Enter a sentence: ").lower()

has_vowel = False

for char in sentence:
    if char in "aeiou":
        has_vowel = True
        break

if has_vowel:
    print("The sentence contains at least one vowel.")
else:
    print("The sentence does NOT contain any vowels.")

#10.Write a program that determines if a triangle is valid (sum of any two sides must be greater than the third side).
side1 = int(input("enter the first side:"))
side2 = int(input("enter the secomd side:"))
side3 = int(input("enter the third side:"))
if (side1+side2) > side3:
    print("The triangle is valid.")
else:
    print("The triangle is not valid")

#11. Build a mini-quiz: ask 3 questions and count how many correct answers the user gets.
score = 0
qns1 = input("what is your name.?")
if qns1 == "lakhan":
    score = score + 1

qns2 = input("what is your caste.? ")
if qns2 == "xettri":
    score = score + 1


qns3 = input("what is my friend name.? ")
if qns3 == "arun":
    score = score + 1
    
print(f"We got {score} answers corect.")


 #Calculate the sum of numbers from 1 to n (n is the user input)
sum = 0
num = int(input("enter the number:"))
for i in range(1,num+1):
    sum = sum + i
print(sum)


#13. Write a program that keeps asking for a password until the correct one is entered.
correct_password = "lakhan@1243"
while True:
    password = input("enter the password:").lower()
    if correct_password == password:
        print("we get the password")
        break
    else:
        print("Password is incorrect,Try again!")
    
#14. Write a program that counts how many vowels are in a string.
string = "my name is lakhan"
count = 0
for i in string:
   if i in "aeiou":
        count = count +1
print(count)