#4. The nth Fibonacci number
#Read n and print the nth Fibonacci number. Use this sequence: 0, 1, 1, 2, 3, 5, …, where 0 is the first term.
n = int(input("Enter the value of n: "))
a, b=0, 1
for _ in range(n):
    a, b=b, a+b
print(a)