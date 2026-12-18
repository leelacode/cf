for _ in range(int(input())):
    n = int(input())
    s = input() + '0'
    c = []
    x = s[0]
    count = 0
    for i in s:
        if i == x:
            count += 1
        else:
            c.append(count)
            count = 1
            x = i
    print(sum([i>1 for i in c]))