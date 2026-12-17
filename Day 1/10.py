#10. Reverse a number
n=int(input("Enter a number: "))
reverse_num=0
while n > 0:
    digit=n%10
    reverse_num=reverse_num*10+digit
    n//=10
print(reverse_num)