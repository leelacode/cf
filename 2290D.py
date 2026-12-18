def find_all(a_str, sub):
    start = 0
    while True:
        start = a_str.find(sub, start)
        if start == -1: return
        yield start
        start += len(sub)
        
for _ in range(int(input())):
    n = int(input())
    s = (input())
    count = 0
    for i in [chr(i) for i in range(122, 97, -1)]:
        if i in s:
            z = find_all(s, i)
            for j in z:
                if s[j] != s[n-j-1]:
                    count += 1
                    s = s.replace(i, chr(ord(i)-1))
                    break
    print(count)