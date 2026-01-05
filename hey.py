#14. Write a program that counts how many vowels are in a string.
string = "my name is lakhan"
count = 0
for i in string:
   if i in "aeiou":
        count = count +1
print(count)