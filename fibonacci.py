n = int(input("Enter a number: "))
a, b = 0, 1
count = 0
print("Fibonacci series:")
while count < n:
    print(a, end=" ")
    c=a+b
    a=b
    b=c
    count += 1