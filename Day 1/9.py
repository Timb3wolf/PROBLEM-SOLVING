#9. Second-smallest number
#Read n numbers and print the second-smallest number among them.
n=int(input("Enter the number of elements: "))
if n<2:
    print("Please enter at least two numbers.")
else:
    numbers=[]
    for _ in range(n):
        num=int(input("Enter a number: "))
        numbers.append(num)
    for i in range(n):
        for j in range(0, n-i-1):
            if numbers[j] > numbers[j+1]:
                numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
    print("The second-smallest number is:", numbers[1])