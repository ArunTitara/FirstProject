#slicing
a = "I am learning ( python."
print(a[5:13])
print(a[16:22])
print(a[0:13])

list = ["cat","dog","arun","cow"]
list[0:2]= "ab"
list[0:3] = "hello","bye"
print(list)

animals = ["cat","dog","apple","cow"]
print(animals[0:4:1])
print(animals[0:4:2])
print(animals[0:4:3])

#print out data in even position

names = ["lakhan","arun","amrit","parash""rakesh"]
get_name = input("enter the username")
if get_name in names:
    print("name exists")
else:
    print("name doesnot exist")

#nested 
a = 10
b = 20
c = 30
