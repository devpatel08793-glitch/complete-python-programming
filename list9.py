numbers=[10,20,10,30,40,50,60]

unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)
        
print("unique numbers from the list is:",unique)