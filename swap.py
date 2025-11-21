a=[5,3,8,2,1,9,0,4]
for i in range(0,len(a)):
    for j in range(i,len(a)):
        if a[i] > a[j]:
            a[i],a[j]=a[j],a[i]
print(a)

                             