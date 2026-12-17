#3. The nth prime number
#Read n and print the nth prime number. Treat 2 as the first prime number.
n=int(input("Enter the value of n: "))
count=0
for num in range(2, 1000):  # Assuming we won't need more than 1000 numbers
    is_prime=True
    for i in range(2, int(num**0.5)+1):
        if num%i==0:
            is_prime=False
            break
    if is_prime:
        count+=1
        if count==n:
            print(num)
            break