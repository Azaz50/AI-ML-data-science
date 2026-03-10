str = input("Enter numbers separated by space: ")


set_str = set()

for ch in str:
    set_str.add(ch)

print(set_str)
print("number of unique characters: ", len(set_str))


