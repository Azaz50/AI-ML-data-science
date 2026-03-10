a = int(input("enter first number"))
b = int(input("enter second number"))

# while (a < b):
#     if (a % 2 == 0):
#         print(a)
#         a = a + 1
#     else:
#         a = a + 1


for num in range(a, b):
    if (num % 2 == 0):
        print(num)
    else:
        continue

