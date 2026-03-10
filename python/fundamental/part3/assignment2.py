# Given a list of integers compute the average of all numbers in the list

# list = [10, 20, 30, 40, 50]
list = list(map(int, input("Enter numbers separated by space: ").split()))

if (len(list) == 0):
    print("list are empty")
else: 
    average = sum(list) / len(list)
    print("Average: ", average)