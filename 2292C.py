import sys


def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(data[idx]); idx += 1
        s = data[idx]; idx += 1

        if n %2 or s == '01'* (n//2) or s == '10'*(n//2):
            answer = 'No'
        else:
            answer = 'Yes'

        out.append(answer)
    print('\n'.join(out))

main()