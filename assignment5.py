
# #1. In a five-star restaurant review system, the stars typically represent the different levels of satisfaction.
# #But what does each of the stars mean?
# #Start by creating a rating variable and set it equal to a decimal number.
# #Make a rating system using an if/elif/else statement:
# #rating greater than 4.5, print 'Extraordinary'
# #rating greater than 4, print 'Excellent'
# #rating greater than 3, print 'Good'
# #rating greater than 2, print 'Fair'
# #Everything else, print 'Poor'

rating_variable = 5.0
if rating_variable > 4.5:
    print("extraordinary")
elif rating_variable > 4:
    print("Excellent")
elif rating_variable > 3:
    print("good")
elif rating_variable > 2:
    print("fair")
else:
    print("poor")
    
    
# #2. Use the random module to create a number from 0 to 5.
# #Then use an if/elif/else statement to print out one of these six random Snapple facts:
# #0 - 'Flamingos turn pink from eating shrimp.'
# #1 - 'The only food that doesn\'t spoil is honey.'
# #2 - 'Shrimp can only swim backwards.'
# #3 - 'A taste bud\'s life span is about 10 days.'
# #4 - 'It is impossible to sneeze while sleeping.'
# #5 - 'It is illegal to sing off-key in North Carolina.'

import random
number = random.randint(0,5)
if number == 0:
    print("Flamings turn pink from eating shrimp")
elif number == 1:
    print("The only food that does\'t spoil is honey.")
elif number == 2:
    print("Shrimp can only swim backwards.")
elif number == 3:
    print("A taste bud\'s life span is about 10 days.")
elif number == 4:
    print("It is impossible to sneeze while sleeping.")
else:
    print("It is illegal to sing off-key in North Carolina")
    
# # 3. Instructions
# # Ah, the four seasons in the year — winter, spring, summer, or fall; all you have to do is call!
# # Ask the user the month number using the input() function.
# # Check for the four seasons using an if/elif/else statement and logical operators:
# # month is 1, 2, 3, print 'Winter'
# # month is 4, 5, 6, print 'Spring'
# # month is 7, 8, 9, print 'Summer'
# # month is 10, 11, 12, print 'Autumn'
# # Everything else is 'Invalid'

user_input = int(input("enter the season number from (1 to 12):"))
if user_input == 1 or user_input == 2 or user_input == 3:
    print("winter")
elif user_input == 4 or user_input == 5 or user_input == 6:
    print("Spring")
elif user_input == 7 or user_input == 8 or user_input == 9:
    print("Summer")
elif user_input == 10 or user_input == 11 or user_input == 12:
    print("Autumn")
else:
    print("Invalid")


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
    




# 2. a countdown from 10 to 1.
# Use a for loop that counts down by using the "step" value in range().
# Inside the loop, print the numbers from 10 to 1, each on its own line.
# When the loop finishes the countdown, print this exact string Happy Coding!
for a in range(10,0,-1):
    print(a)
print("Happy coding")


# 3. Suppose we have a pair of dice.
# In dice games, "snake eyes" means rolling two 1s. Why is it called that? Because two small dots look like a pair of snake eyes. 🐍👀
# It’s the lowest possible roll (1 + 1 = 2) and is seen as bad luck.
# Let's keep rerolling two dice until we get snake eyes.
# Nope
# Nope
# Nope
# Nope
# Snake eyes!
# First, use the random module to “roll” the two dice.
# Each die (named die1 and die2) should have an integer value from 1 to 6.
# Store the sum of the two random values in variable named total.
# Using a while loop, check if total is 2. If it isn't, print the string 'Nope' and keep "rerolling" the dice.
# Let the loop run until the total is 2, then print 'Snake eyes!

import random
die1 = random.randint(1,6)
die2 = random.randint(1,6)
total = die1 + die2
 
while total != 2:
     print("nope")
     die1 = random.randint(1,6)
     die2 = random.randint(1,6)
     total = die1 + die2
print("snake eyes!")
     