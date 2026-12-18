for t in range(int(input())):
    a = list(map(int, input().split()))
    a = sorted(a)
    print('yes' if a[0]+1 == a[2]-1 == a[1] else 'no')