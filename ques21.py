n = int(input())
l = []
for i in range(n):
    m = input()
    words = m.split(" ")
    if words[0] == "add":
        l.append(words[1])
    elif words[0] == "remove":
        l.remove(words[1])
    else:
        l=l
print(l)
