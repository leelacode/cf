for t in range(int(input())):
    n = int(input())
    s = input()
    p = 'R'
    count = 0
    for i in s:
        if i == p:
            p = (p == 'B') and 'R' or 'B'
            continue
        else:
            count += 1
    print(count)