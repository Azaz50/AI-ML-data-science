#Ask the user for a string and check whether it is a palindrome or not.

# str = input("Enter String: ");

# # method 1
# # Remove spaces and convert to lowercase for case-insensitive palindrome check
# clean_str = str.replace(" ", "").lower();

# if (clean_str == clean_str[::-1]):
#     print("Palindrome");
# else:
#     print("Not Palindrome");


# method 2
str = input("Enter String: ");
clean_str = str.replace(" ", "").lower();

is_palindrome = True

left = 0
right = len(clean_str) - 1

while (left < right):
    if (clean_str[left] != clean_str[right]):
        is_palindrome = False
        break
    left += 1
    right -= 1

if (is_palindrome):
    print("Palindrome");
else:
    print("Not Palindrome");

