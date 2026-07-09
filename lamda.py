
#syntax of lambda function
lambda arguments: expression

#lamda

square = lambda x: x ** 2
multiply = lambda x, y: x * y

print(square(5))  # Output: 25
print(multiply(3, 4))  # Output: 12

#lambda with filter
nums = [1, 2, 3, 4, 5]
even = list(filter(lambda x: x % 2 == 0, nums))
print(even)  # Output: [2, 4]

