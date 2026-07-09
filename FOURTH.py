a=int(input("enter a number"))

b=int(input("enter second number"))
      
c=int(input("enter third number"))

if a+b>c and b+c>a and c+a>b:
    print("triangle is possible")
else:
    print("triangle is not possible")
