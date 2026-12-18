for t in range(int(input())):
    n, k = map(int, input().split())
    s = input()
    if k > n//2:
        print(-1)
    else:
        print(s[:k].count('L') + s[-k:].count('R'))