#check nextjs exists in the lists
words = [
    "python",
    "developer",
    "backend",
    "database",
    "framework",
    "api",
    "server",
    "request",
    "response",
    "deployment"
]
print("nextjs" in words)

#check if a exists in b
a = [1,2,3,4]
b = [1,2,3,4]
print(a in b)

#remove duplicate datas from list
words = ["python","api","backend","python","database","api","server","backend","deployment","python"
]
a = set(words)
print(a)

# check if lion exist in the tuple
animals = ("cat","dog","cow","goat")
print("lion" in animals)

# get a 2 number from user
# and compare if the first number is greater than the later
num_1 = input("enter the first number")
num_2 = input("enter the second number")
if(num_1>num_2):
    print(f"{num_1} is greater than {num_2}")
else:
    print(f"{num_2} is greater than {num_1}")
    
# change the data apple to tiger
animals = ("cat","dog","apple","cow","goat")
lists = list(animals)
print(lists)
lists[2] = "tiger"
print(lists)

