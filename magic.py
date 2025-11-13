n = 5
a = [[0 for _ in range(n)] for _ in range(n)]
for row in a:
    print(row)
for r in range(5):
    for c in range(5):
        r = 2, c = 4
for i in range(1, n*n+1):
    print(f"{r},{c}")
    r -= 1
    c += 1

    if r == -1 and c == n:
        r = 0
        c = n - 2
    elif r == -1:
        r = n - 1
    elif c == n:
        c = 0
    elif a[r][c] != 0:
        r= 0
        c= n-2
for row in a:
    print(row)
