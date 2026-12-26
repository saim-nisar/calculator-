# Simple Calculator by Saim Nisar

print("--- Calculator ---")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Choose your option (1-4): ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == "1":
    print("Answer is:", num1 + num2)
elif choice == "2":
    print("Answer is:", num1 - num2)
elif choice == "3":
    print("Answer is:", num1 * num2)
elif choice == "4":
    if num2 == 0:
        print("Cannot divide by zero!")
    else:
        print("Answer is:", num1 / num2)
else:
    print("Invalid option!")
