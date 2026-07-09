s = "Hello, World!"

#case

print(s.upper())
print(s.lower())
print(s.title())

#strip

print(s.strip())
print(s.lstrip())

#replace & split

s2= "python is a programming language"
print(s2.replace("python", "Java"))
print(s2.split())

#join
print("-".join(s2.split()))

#find
print(s2.find("is"))
print(s2.startswith("python"))
print(s2.endswith("language"))
print(s2.count("a"))


#f strings
name = "Alice"
age = 30
print(f"Hello, my name is {name} and I am {age} years old.")