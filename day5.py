#loop
# while loop 
a = 0
b = 5
while a < b:
    print("hi")
    a = a + 1
    
# continue:end the current iteration and start new iteration


a = 0
b = 10
while a < b:
    a = a + 1
    if a == 2:
        continue
    print("hello world",a)
    
# break:terminate the loop
a = 0
b = 10
while a < b:
    a = a + 1
    if a == 5:
        break
    print("hello world",a)
    
