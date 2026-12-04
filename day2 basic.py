"""
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Select operation:")
print("1. Addition")
print("2. Subtraction")         
print("3. Multiplication")
print("4. Division")
print("5. Square")
print("6. floor Division")
print("7.Remainder")
choice = input("Enter choice (1/2/3/4/5/6/7): ")
if choice == '1':
    result = num1 + num2
    print(f"The result of addition is: {result}")
elif choice == '2':
    result = num1 - num2
    print(f"The result of subtraction is: {result}")    
elif choice == '3':
    result = num1 * num2
    print(f"The result of multiplication is: {result}")
elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print(f"The result of division is: {result}")
    else:
        print("Error! Not Valid.")
elif choice == '5':
    result = num1 ** 2
    print(f"The square of the first number is: {result}")
elif choice == '6':
    if num2 != 0:
        result = num1 // num2
        print(f"The result of floor division is: {result}")
    else:
        print("Error! Division by zero is not allowed.")
elif choice == '7':
    if num2 != 0:
        result = num1 % num2
        print(f"The remainder is: {result}")
    else:
        print("Error! Division by zero is not allowed.")
else:
    print("Invalid input! Please enter a valid choice (1/2/3/4/5/6/7).")

#Number Comparison Program
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Select operation:")
print("1. Equal")
print("2. not Equal")         
print("3. less than")
print("4. greater than")
print("5. less than equal")
print("6. greater than equal")
print("One At a time it returns True if condition is met or else False")
choice=int(input("Enter Your Input =>(1/2/3/4/5/6) among the given options:"))
if choice == 1:
    print (num1==num2)
elif choice == 2:
    print(num1 != num2)
elif choice == 3:
    print(num1 < num2)
elif choice == 4:
    print(num1 > num2)
elif choice == 5:
    print(num1 <= num2)
elif choice == 6:
    print(num1 >= num2)
else:
    print("Invalid input! Please enter a valid choice (1/2/3/4/5/6).")
"""
#Assignment Operators Demonstration

nums=50
num = nums
num += 5
print (num)
num -= 5
print(num)
num*=2
print(num)
num/=2
print(num)
num//=2
print(num)
num =22
print(num)
num%=5
print(num)
num**=5
print(num)