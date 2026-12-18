for _ in range(int(input())):
    l, a, b = map(int, input().split())
    ca, cb = 0, 0
    sa = set()
    sb = set()
    while True:
        x = (ca+a)%l
        if x not in sa:
            sa.add(x)
            ca += a
        else:
            break
    while True:
        x = (cb+b)%l
        if x not in sb:
            sb.add(x)
            cb += b
        else:
            break
    print(len(sa.intersection(sb)))