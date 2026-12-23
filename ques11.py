n = list(map(int, input().split()))
avg = int(sum(n) / len(n))
l = []
for i in n:
    if i > avg:
        l.append(i)
    else:
        l = l
print(len(l))
