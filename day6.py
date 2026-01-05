#iterable : sequential datatype
#iteration : the process of moving from first index to last index of the iterable
#iterator : is a variable that is used to perform iteration is iterable

a = ["a","b",1,2,3,4]
for i in a:
    print("hello world",i)

hobbies = ["playing ml","badminton","sleeping","cycling"]
for a in hobbies:
    print(f"I enjoy {a} in free timee.")


#exception handling
try:
    a = int(input("enter the number:"))
    print(a+10)
except ValueError:
    print("enter the number")
except NameError:
    print("a is not defined")
except:
    print("Except block")
