for _ in range(int(input())):
    n, c = input().split()
    s = input()
    n = int(n)
    cost = 0
    for i in range(n//2):
        if s[i] == s[-i-1]:
            continue
        elif s[i] == c or s[-i-1] == c:
            cost += 1
        else:
            cost += 2
    print(cost)