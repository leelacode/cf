for t in range(int(input())):
    a = list(map(int, input().split()))
    a.sort()
    print(a[1] if a[0]+a[1]<a[2] else a[2]-a[0])