for _ in range(int(input())):
    n = int(input())
    p = list(map(int, input().split()))
    a = [0]*n + [1]
    d = 0
    for i in range(n):
        a[p[i]-1] = i+1
    for i in range(n):
        d += abs(a[i+1] - a[i])
    print(d)