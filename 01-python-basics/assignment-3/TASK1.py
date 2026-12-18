# Function to calculate factorial
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

# Take input from the user
num = int(input("Enter a number: "))

# Call the function and print the result
result = factorial(num)
print("Factorial of", num, "is:", result)