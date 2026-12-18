for _ in range(int(input())):
    s = list(input())
    s.remove('0')
    s.remove('1')
    print(''.join(s))