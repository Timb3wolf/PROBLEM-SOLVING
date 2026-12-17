#1. Sort in ascending order
# Read n numbers and print them in ascending order
n = int(input("Enter the number of elements: "))
numbers = []
for _ in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

for i in range(n):
    for j in range(0, n-i-1):
        if numbers[j] > numbers[j+1]:
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]

for num in numbers:
    print(num, end=" ")