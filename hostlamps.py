for _ in range(int(input())):
    n = int(input())
    s = [0] + [0]*n
    i = 1
    for k in range(1, n+1):
        while(k*i <= n):
            if s[k*i]:
                s[k*i] = 0
            else:
                s[k*i] = 1
            i += 1
        if k+1 <= n and s[k] == 1:
            if s[k+1]:
                s[k+1] = 0
            else:
                s[k+1] = 1
        i = 1
    print(sum(s))