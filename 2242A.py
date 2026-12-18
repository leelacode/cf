for t in range(int(input())):
    k = int(input())
    c = map(int, input().split())
    count = 0
    f = False
    for i in c:
        if (count and i>1) or i > 2:
            f = True
            break
        elif i>1:
            count += 1
    print('yes' if f else 'no')