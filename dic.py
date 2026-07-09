# dic : key value pair,ordered

student = {"name":"john","age":25,"city":"new york"}

#access
print(student["name"])
print(student.get("age"))

#add update
student["grade"]="A"
student.update({"age":26,"city":"los angeles"})

#delete
student.pop("grade")
del student["city"]

#dict comprehension
squares = {x: x**2 for x in range(1, 6)}
print(squares)  # prints {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
