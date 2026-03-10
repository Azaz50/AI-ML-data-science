# Write a function to return the count of number of digits in a number

def print_digit(n):
    count = 0
    while (n > 0):
        digit = n % 10
        count +=1
        n = n // 10
    print(count)

n = int(input("enter a number"))

print_digit(n)