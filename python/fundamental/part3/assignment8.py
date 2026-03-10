# Q8. Write a program to check whether two lists share no common elements.
# share no common elements listl
# share common elements listl

# example: 
# share no common elements list1 = [1, 2, 3, 4, 5] list2 = [6, 7, 8, 9, 10]
# share common elements list1 = [1, 2, 3, 4, 5] list2 = [2, 4, 6, 8, 10]


list1 = list(map(int, input("Enter numbers separated by spcae: ").split()))
list2 = list(map(int, input("Enter numbers separated by spcae: ").split()))

common_found = False

for num in list1:
    if (num in list2):
        common_found = True
        break

if (common_found):
    print("Share common elements")
else:
    print("Share no common elements")