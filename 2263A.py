for t in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    print('Elsie' if a.count(0) > a.count(1) else 'Bessie')