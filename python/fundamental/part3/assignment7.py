# Q7. Write a program that takes a string from the user and prints the number of
# spaces in the string.

str = input("Enter String: ")

spaces = 0

for char in str:
    if (char == " "):
        spaces += 1

print("Number of spaces: ", spaces)