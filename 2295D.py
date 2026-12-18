for _ in range(int(input())):
    n = int(input())
    s = input()
    m = 0
    count = 0
    current = s[0]
    for i in range(n):
        if s[i] == current:
            m += 1
        elif s[i] != current:
            if s[i] == 'L' and current == 'R':
                count += m
            