for T in range(int(input())):
    n, m = map(int, input().split())
    a = map(int, input().split())
    b = map(int, input().split())
    c, d = 0, 0
    try:
        i = next(a)
        for j in range(n-1):
            x = next(a)
            c += i - x + 1
            i = x
    except StopIteration: pass
    c += i
    try:
        i = next(b)
        for j in range(m-1):
            x = next(b)
            d += i - x + 1
            i = x
    except StopIteration: pass
    d += i
    print(c>=d and 1 or 2)