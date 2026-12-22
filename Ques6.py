word = input()
L = word.split(",")
a = []
for i in L:
    a.append(i)
print(",".join(a[::-1]))