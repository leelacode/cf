for t in range(int(input())):
    n = int(input())
    a = sorted(map(int, input().split()))
    first, middle, last = set(), [], set()
    f, l = 0, 0
    for i in a:
        if i > f:
            first.add(i)
            f = i
        elif i > l:
            last.add(i)
            l = i
        else:
            middle.append(i)
    print(len(first)+len(last))
    res = sorted(first) + middle + sorted(last, reverse=True)
    print(*res)