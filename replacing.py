a=[2,3,5,7,2,3,4,9]
for i in range(0,len(a)):
    for j in range(i+1,len(a)):
        if(a[i]==a[j]):
            a[j]=0
print(a)