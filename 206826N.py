a, b, x, y = map(int, input().split())
print(max(x, y) + max(a-x, b-y))