n = 29
if n > 1:
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
           print("is not a prime")
           break 
    else:
        print("is a prime")
else:
    print("is not a prime")
