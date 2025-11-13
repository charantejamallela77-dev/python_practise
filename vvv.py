n=5
a=[[0,0,0,0,0],
   [0,0,0,0,0],
   [0,0,0,0,0],
   [0,0,0,0,0],
   [0,0,0,0,0]]
r=0
c=2
for i in range(1,26):
    print(f"{r},{c}")
    a[r][c]=i
    r-=1
    c+=1   
    if r == -1 and c==n:
        r +=2
        c -=1
    elif r == -1:
        r = n-1
    elif c == n:
        c = 0
    elif a[r][c]!=0:
        r+=2
        c-=1

for row in a:
    print(row)

