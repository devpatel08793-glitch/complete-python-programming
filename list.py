fruits = ["apple", "banana",]
fruits.append("cherry")
print(fruits)

#insert an item at a specific index
fruits.insert(1, "orange")
print(fruits[1])

#remove an item from the list
fruits.remove("banana")
print(fruits)

#slicing
nums = [1, 2, 3, 4, 5]
print(nums[1:4])  # prints [2, 3, 4]
print(nums[:3])   # prints [1, 2, 3]
print(nums[:-1])   # prints [1, 2, 3, 4]  

#sort & reverse
nums.sort()
nums.sort(reverse=True)
nums.reverse()
print(nums)  # prints [5, 4, 3, 2, 1]

#count & index
nums= [1, 2, 3, 2, 4]
print(nums.count(2))  # prints 2
print(nums.index(3))  # prints 2

