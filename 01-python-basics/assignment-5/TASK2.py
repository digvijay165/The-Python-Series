# Task 2: Demonstrate List Slicing

# Create a list of numbers from 1 to 10 using range()
numbers = list(range(1, 11))

# Extract the first five elements using slicing
first_five = numbers[:5]

# Reverse the extracted elements using reverse slicing
reversed_list = first_five[::-1]

# Print the results
print("Original list:", numbers)
print("Extracted first five elements:", first_five)
print("Reversed extracted elements:", reversed_list)