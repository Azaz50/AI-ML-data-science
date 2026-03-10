import getpass

num = int(getpass.getpass("Enter a number: "))

guess = int(getpass.getpass("Enter your guess: "))

while (True):
    if guess > num:
        print("Your guess is too high")
    elif guess < num:
        print("Your guess is too low")
    else:
        print("Your guess is correct")
        break
    
    guess = int(getpass.getpass("Enter your guess: "))












# import msvcrt
# import getpass

# def input_with_stars(prompt=''):
#     print(prompt, end='', flush=True)
#     result = ""
#     while True:
#         char = msvcrt.getch()

#         # Enter key
#         if char in (b'\r', b'\n'):
#             print()
#             break
        
#         # Backspace key
#         if char == b'\x08':
#             if len(result) > 0:
#                 result = result[:-1]
#                 print('\b \b', end='', flush=True)
#             continue
        
#         # Regular character
#         if char.decode().isdigit():   # allow only digits
#             result += char.decode()
#             print('*', end='', flush=True)

#     return result


# num = int(input_with_stars("Enter a secret number: "))
# guess = int(input("Enter your guess: "))

# while (True):
#     if guess > num:
#         print("Your guess is too high")
#     elif guess < num:
#         print("Your guess is too low")
#     else:
#         print("Your guess is correct")
#         break
    
#     guess = int(input("Enter your guess: "))

