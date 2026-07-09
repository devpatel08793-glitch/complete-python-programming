#tuple is immutable data type

coords=(10,20)
rgb=(255,128,0)

#indexing & slicing works same as list

print(coords[0])  # prints 10
print(rgb[1:])  # prints (128, 0)

#methods count() & index() are available for tuple

t=(1,2,3,2,4)
print(t.count(2))  # prints 2
print(t.index(3))  # prints 2

#unpacking
x,y=coords
print(x)  # prints 10
print(y)  # prints 20

a, *rest = (1,2,3,4,5)
print(a,rest)  # prints 1 (2, 3, 4, 5)


#converting list to tuple
lst=list(t)
t2=tuple(lst)