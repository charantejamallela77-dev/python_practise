a=626
temp=a
c=0

c=(c*10)+(a%10)
a=a//10

c=(c*10)+(a%10)
a=a//10

c=(c*10)+(a%10)
a=a//10

print("reversed number:",c)

if temp==c:
    print("yes palindrome")
else:
    print("not palindrome")
