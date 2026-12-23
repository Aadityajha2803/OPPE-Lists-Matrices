n = list(map(int, input().split()))
l = []
for i in n:
    if i % 2 == 0:
        l.append(i)
    else:
        l = l
print(l)
