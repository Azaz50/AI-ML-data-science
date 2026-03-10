# Write a function to return the sum of digits of a number

n = int(input("enter a number"))

def print_sum_of_digit(n):
    original = n
    sum = 0
    while (n > 0):
        digit = n % 10
        sum = sum + digit
        n = n // 10
    print(f"sum of digits of {original} is {sum}")


print_sum_of_digit(n)