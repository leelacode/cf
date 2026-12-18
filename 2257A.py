for T in range(int(input())):
    m, n = map(int, input().split())
    a = []
    for i in range(m):
        a.append(input()[0].upper())
    f = True
    for i in range(n):
        x = list(input())
        for j in x:
            if j not in a:
                f = False
                break
    print(f and 'yes' or 'no')