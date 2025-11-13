n=10
count=0
num=2
sum=0
while count<n:
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            break
    else:
        sum += num
        print(num,end=" ")
        count += 1
    num+=1
print("sum of first",n,"prime numbers:", sum)