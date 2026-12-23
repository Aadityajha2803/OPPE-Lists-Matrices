n = list(map(int, input().split()))
m = max(n)
while m in n:
    n.remove(m)
print(max(n))
