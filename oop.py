class intro:
    name =  "lakhan"    #class age and contact_no are attributes
    age = 21
    contact_no = 9769900375

hehe = intro()    #hehe is object
print(hehe.name)


hehe.name = "changed"
print(hehe.name)

another = intro()
print(another.age)



class car:
    brand = None
    color = None
    wheels = None
    
car1 = car()
print(car1.brand)
print(car1.color)
print(car1.wheels)
car2 = car()
car2.wheel = "5 wheels"
print(car2.wheel)

#to get all attributes at once
def get_details(self,brand,color,wheels):
    self.brand = brand
    self.color = color
    self.wheels = wheels
car1.get_details("thar","black","4")
print(car1.brand)