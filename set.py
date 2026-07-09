s1={1,2,3,4}
s2={3,4,5,6}

#add or remove elements from set
s1.add(5)
s1.discard(2)
s1.remove(3)


#set operationsq

print(s1.union(s2))  # prints {1, 4, 5, 6}
print(s1 & s2)  # prints {4, 5}
print(s1 - s2)  # prints {1}
print (s1 ^ s2)  # prints {1, 6}

#subset & superset
a={1,2}
b={1,2,3,4}
print(a.issubset(b))  # prints True
print(b.issuperset(a))  # prints True

#remove duplicates from list
my_list = [1, 2, 2, 3, 3, 4, 4, 5]
unique=list(set(my_list))
print(unique)  # prints [1, 2, 3, 4, 5]


