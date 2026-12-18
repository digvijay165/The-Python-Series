# Write and append data to a file

# Take input from the user
text = input("Enter text to write to the file: ")

# Write data to the file
file = open("output.txt", "w")
file.write(text + "\n")
file.close()

print("Data successfully written to output.txt.")

# Take additional input
more_text = input("Enter additional text to append: ")

# Append data to the file
file = open("output.txt", "a")
file.write(more_text + "\n")
file.close()

print("Data successfully appended.")

# Read and display the final content
file = open("output.txt", "r")
print("\nFinal content of output.txt:")
print(file.read())
file.close()