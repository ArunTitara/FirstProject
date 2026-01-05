#Reading the file
with open("example.txt", "r") as file:
    content = file.read()
    print(content)

#Reading line by line
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())

#writing(writing over existing file)
with open("example.txt", "w") as file:
    file.write("Hello, world!")

#appending (adds to the end)
with open("example.txt", "a") as file:
    file.write("\nNew line added")
