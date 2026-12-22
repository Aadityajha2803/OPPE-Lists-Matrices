num = input()
num = num.split(",")
a = []
for i in num:
    val = float(i)
    if val.is_integer():
        a.append(int(val))
    else:
        a.append(val)
a = sorted(a, reverse = True)
print(a)