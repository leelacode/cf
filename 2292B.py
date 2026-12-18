for _ in range(int(input())):
    n, k, p = map(int, input().split())
    joy, i = 0, 0
    a = sorted(map(int, input().split()))
    while True:
        x = sum(a[i:i+k])
        if x > p:
            joy += x
        else:
            joy += p
        i += k
        if n-i < k:
            break
    joy += sum(a[n-(n%k):])
    print(joy)