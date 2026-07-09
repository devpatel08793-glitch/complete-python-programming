arr = [10, 20, 30, 40, 50]
key = int(input("Enter the number to search: "))
if key in arr:
    print("element is present in the list:", (key))
else:
    print("element is not present in the list:", (key))