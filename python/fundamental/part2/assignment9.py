def is_prime(n):
    if (n <= 1):
        print(f"{n} is not a prime number")
        return False
    if (n == 2):
        print(f"{n} is a prime number")
        return True
    if (n % 2 == 0):
        print(f"{n} is not a prime number")
        return False
    
    i = 3
    while (i * i <= n):
        if (n % i == 0):
            print(f"{n} is not a prime number")
            return False
        i = i +2

    print(f"{n} is a prime number")
    return True



n = int(input("enter a number"))

is_prime(n)

