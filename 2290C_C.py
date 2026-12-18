import sys


def main():
    data = sys.stdin.buffer.read().split()
    t, pos = int(data[0]), 1
    out = []
    for _ in range(t):
        n = int(data[pos]); pos += 1
        a = sorted(map(int, data[pos:pos+n])); pos += n
        left, mid, right = [], [], []
        for x in a:
            if not left or x > left[-1]:
                left.append(x)
            elif not right or x > right[-1]:
                right.append(x)
            else:
                mid.append(x)
        out.append(str(len(left) + len(right)))
        out.append(' '.join(map(str, left + mid + right[::-1])))
    print('\n'.join(out))
main()