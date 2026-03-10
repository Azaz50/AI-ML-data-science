list = [1, 2, 3, 4, 1, 3, 4, 1, 2, 4, 7, 9, 7]
list1 = []

for num in list:
    if (list.count(num) > 1):
        print("Duplicate found: ", num)
        list1.append(num)
else:
    print("No duplicate found")


print(list1)