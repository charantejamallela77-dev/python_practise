i=1
j=1
n=5
while(i<=n):
    print(i)
    j=1
    while(j<=n):
        print(j)
        if (j%2==0):
            i+=2
        j += 1
    print("")
    i += 1

print(i,j)