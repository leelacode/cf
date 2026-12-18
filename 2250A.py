for _ in range(int(input())):
    n = int(input())
    a = map(int, input().split())
    curr_max, curr_min = 10**9, 1
    if n%2:
        print('no')
    else:
        for i in range(n//2):
            curr_max = min(curr_max, next(a))
            curr_min = max(curr_min, next(a))
        if curr_min + 1 < curr_max:
            print('yes')
        else:
            print('no')