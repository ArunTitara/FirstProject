#identity operator : output boolean
#is operator
#
a = 10
b = 15
print(a is b)
print(id(a)) #gives memory location
print(id(b))

#is not operator
print(a is not b)

#membership operator : checks if data exist or not in sequential output
 
data = "mindrisers"
print("d" in data)
print("nd" in data)

data = ["a","b","c","d"]
print("a" in data)
print("l" not in data)
#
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
    "deployment"]
print("nextjs" in words)

a = [1,2,3,4]
b = [1,2,3,4]
print(a in b)

#typecasting
#list
a = "120"
print(list(a))
print(type(a))

#tuple
print(tuple(a))

#set
print(set(a))

#dictionary
b = [("1","apple"),("2","banana")]
print(dict(b))

a = "i am learning ( python."
print(a[15])

#todo
