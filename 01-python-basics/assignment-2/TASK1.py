# Task 1: Check if a Number is Even or Odd

# Take an integer input from the user
number = int(input("Enter a number: "))

# Check if the number is divisible by 2
if number % 2 == 0:

    # This block runs if the number is even
    print(number, "is an even number.")
else:
    # This block runs if the number is odd
    print(number, "is an odd number.")
