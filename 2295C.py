for _ in range(int(input())):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
    b = ['-']* n
    f = True
    for i in range(1, n):
        if a[i] < a[i-1]:
            if a[i] + x >= a[i-1] and a[i]*x >= a[i-1]:
                if a[i]+x > a[i]*x:
                    b[i] = '*'
                    a[i] *= x
                else:
                    b[i] = '+'
                    a[i] += x
            elif a[i]+ x >= a[i-1]:
                b[i] = '+'
                a[i] += x
            elif a[i] * x >= a[i-1]:
                b[i] = '*'
                a[i] *= x
            else:
                f = False
                break
    print(''.join(b) if f else -1)