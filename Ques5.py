num = input()
L = num.split(" ")
a = []
for i in L:
    a.append(int(float(i)))
a = sorted(a, reverse=True)
print(",".join((map(str, a))))


