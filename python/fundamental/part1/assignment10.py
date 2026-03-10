num = input("Enter a decimal number: ")

# Split into integer and fractional parts
if "." in num:
    integer_part, fractional_part = num.split(".")
    print("Integer part:", integer_part)
    print("Fractional part: ."+fractional_part)
else:
    print("No decimal point found!")
    print("Integer part:", num)
    print("Fractional part: 0")
