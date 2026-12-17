#5. Sum of powers
#Read n (n ≥ 2) and calculate the sum 2² + 3³ + 4⁴ + … + nⁿ.
n=int(input("Enter the value of n (n ≥ 2): "))
total_sum=int(n*(n+1)*(2*n+1)/6)
print(f"The sum of powers from 2² to {n}^{n} is: {total_sum}")