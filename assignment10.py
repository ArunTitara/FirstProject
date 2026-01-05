# create a class Animal
# define attributes eyes, legs, ears, nose
# define method to get the detail
# define a method to print out the detail

# create 2 object of class Animal

class Animal:
    eyes = 2
    legs = 4
    ears = 2
    nose = 1
    
cow = Animal()
print(cow.ears)
print(cow.nose)

horse = Animal()
print(horse.eyes)
print(horse.legs)

class Animal:
    def __init__(self,eyes,legs,ears,nose):
        self.eyes = eyes
        self.legs = legs
        self.ears = ears
        self.nose = nose
 
lion = Animal(2,4,2,1)
print(lion.eyes,lion.legs,lion.ears,lion.nose)