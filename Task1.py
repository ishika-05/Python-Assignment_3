def factorial(n):
    f=1
    if(n==0):
        return 1
    else:
        while (n >= 1 and n != 0):
            f = f * n
            n = n - 1
        return f

num=int(input("Enter a number: "))
print(f"Factorial of {num} is: {factorial(num)}")

