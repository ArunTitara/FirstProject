class Animal:
    def __init__(self, eyes, legs, ears, nose):
        self.eyes = eyes
        self.legs = legs
        self.ears = ears
        self.nose = nose

    def print_details(self):
        print("Eyes:", self.eyes)
        print("Ears:", self.ears)
        print("Nose:", self.nose)
        print("Legs:", self.legs)
        print("___________")



animal1 = Animal(2, 4, 2, 1)
animal2 = Animal(2, 4, 2, 1)


animal1.print_details()
animal2.print_details()
