for _ in range(int(input())):
    n = int(input())
    a = sorted(map(int, input().split()))
    f = -1
    for i in a:
        if i not in (2, 5, 8, 11, 14):
            f = i
            break
    print(f)